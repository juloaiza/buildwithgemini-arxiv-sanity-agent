"""Minimal FastAPI proxy for ArXiv Sanity Preserver agent."""

import os
import uuid

import google.auth
import google.auth.transport.requests
import httpx
from a2a.client import ClientConfig, ClientFactory
from a2a.types import (
    AgentCard,
    Message,
    Part,
    Role,
    TaskArtifactUpdateEvent,
    TextPart,
    TransportProtocol,
)
try:
    from a2a.types import FilePart
except ImportError:
    FilePart = None

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles

RESOURCE = os.environ.get("AGENT_ENGINE_RESOURCE_NAME", "")
AGENT_DIRECTORY = os.environ.get("AGENT_DIRECTORY", "arxiv_sanity_agent")

_A2UI_MIME = "application/json+a2ui"

_creds, _ = google.auth.default(
    scopes=["https://www.googleapis.com/auth/cloud-platform"]
)


def _auth_headers() -> dict[str, str]:
    _creds.refresh(google.auth.transport.requests.Request())
    return {
        "Authorization": f"Bearer {_creds.token}",
        "Content-Type": "application/json",
    }


app = FastAPI()


@app.exception_handler(Exception)
async def _json_errors(request: Request, exc: Exception):
    return JSONResponse(
        status_code=200,
        content={
            "parts": [{"kind": "text", "text": f"Error: {type(exc).__name__}: {exc}"}]
        },
    )


_contexts: dict[str, str] = {}
_card: AgentCard | None = None


async def _get_card(client: httpx.AsyncClient) -> AgentCard:
    global _card
    if _card is None:
        if not RESOURCE:
            raise ValueError("AGENT_ENGINE_RESOURCE_NAME environment variable is not set.")
        location = RESOURCE.split("/locations/")[1].split("/")[0]
        a2a_base = f"https://{location}-aiplatform.googleapis.com/reasoningEngines/v1/{RESOURCE}/api/a2a/{AGENT_DIRECTORY}"
        a2a_card_url = f"{a2a_base}/.well-known/agent-card.json"
        resp = await client.get(a2a_card_url)
        resp.raise_for_status()
        rj = resp.json()
        rj["url"] = a2a_base
        for key in ("additionalInterfaces", "supportedInterfaces"):
            if key in rj and isinstance(rj[key], list):
                for item in rj[key]:
                    if isinstance(item, dict):
                        item["url"] = a2a_base
        card = AgentCard(**rj)
        card.url = a2a_base
        if hasattr(card, "additional_interfaces") and card.additional_interfaces:
            for interface in card.additional_interfaces:
                interface.url = a2a_base
        if hasattr(card, "supported_interfaces") and card.supported_interfaces:
            for interface in card.supported_interfaces:
                interface.url = a2a_base
        _card = card
    return _card


def _extract_parts(parts: list) -> list[dict]:
    out: list[dict] = []
    for p in parts:
        root = getattr(p, "root", p)
        text_val = getattr(root, "text", None)
        if isinstance(text_val, str) and text_val:
            out.append({"kind": "text", "text": text_val})
            continue

        data_val = getattr(root, "data", None)
        if data_val is not None:
            if isinstance(data_val, dict):
                meta = data_val.get("metadata") or getattr(root, "metadata", None) or {}
                mime = meta.get("mimeType") if isinstance(meta, dict) else None
                inner_data = data_val.get("data") if "data" in data_val else data_val
                if mime == _A2UI_MIME:
                    out.append({"kind": "a2ui", "data": inner_data})
                elif isinstance(inner_data, dict) and any(k in inner_data for k in ("surfaceUpdate", "beginRendering", "deleteSurface")):
                    out.append({"kind": "a2ui", "data": inner_data})
                else:
                    out.append({"kind": "a2ui" if mime == _A2UI_MIME else "text", "text" if mime != _A2UI_MIME else "data": inner_data})
            elif isinstance(data_val, str):
                if "<a2ui-json>" in data_val or _A2UI_MIME in data_val or "surfaceUpdate" in data_val:
                    out.append({"kind": "text", "text": data_val})
                else:
                    out.append({"kind": "text", "text": data_val})
            continue

        if (FilePart is not None and isinstance(root, FilePart)) or getattr(root, "file", None) is not None:
            uri = getattr(getattr(root, "file", None), "uri", None)
            if uri:
                out.append({"kind": "text", "text": uri})
    return out


@app.post("/chat")
async def chat(req: Request):
    body = await req.json()
    message = body.get("message", "")
    user_id = body.get("user_id") or "web-user"
    parts: list[dict] = []

    async with httpx.AsyncClient(headers=_auth_headers(), timeout=120) as client:
        card = await _get_card(client)
        factory = ClientFactory(
            ClientConfig(
                supported_transports=[
                    TransportProtocol.jsonrpc,
                    TransportProtocol.http_json,
                ],
                httpx_client=client,
            )
        )
        a2a_client = factory.create(card)

        msg = Message(
            message_id=str(uuid.uuid4()),
            role=Role.user,
            parts=[Part(root=TextPart(text=message))],
            context_id=_contexts.get(user_id),
        )

        last_task = None
        got_artifact_update = False
        async for event in a2a_client.send_message(msg):
            if not isinstance(event, tuple):
                continue
            task, update = event
            if task is not None:
                last_task = task
                if getattr(task, "context_id", None):
                    _contexts[user_id] = task.context_id
            if isinstance(update, TaskArtifactUpdateEvent):
                got_artifact_update = True
                parts.extend(_extract_parts(update.artifact.parts))

        if not got_artifact_update and last_task is not None:
            for artifact in getattr(last_task, "artifacts", None) or []:
                parts.extend(_extract_parts(artifact.parts))

    if not parts:
        parts = [{"kind": "text", "text": "(The agent didn't return a reply.)"}]
    return JSONResponse({"parts": parts})


app.mount("/", StaticFiles(directory="static", html=True), name="static")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))
