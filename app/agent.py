"""Root ADK Agent for ArXiv Sanity Preserver with A2UI v0.8 card rendering."""

from a2ui.schema.manager import A2uiSchemaManager
from a2ui.basic_catalog.provider import BasicCatalog
from google.adk.agents import Agent

from app.a2ui_utils import a2ui_callback
from app.tools import (
    search_papers,
    get_similar_papers,
    bookmark_paper,
    get_user_library,
    summarize_paper,
    generate_graphical_abstract,
    browse_arxiv_taxonomy,
)

schema_manager = A2uiSchemaManager(
    version="0.8",
    catalogs=[BasicCatalog.get_config("0.8")],
)

instruction = schema_manager.generate_system_prompt(
    role_description="You are ArXiv Sanity Preserver, an intelligent AI research assistant helping researchers discover, search, bookmark, rank, and summarize academic preprints using the official arXiv category taxonomy.",
    workflow_description="Analyze user requests and call tools to search or manage papers or browse arXiv category taxonomy. You can search papers by natural language category names (e.g. 'natural language processing', 'machine learning', 'vision') or category codes ('cs.CL', 'cs.LG', 'cs.CV'). When returning paper search results, libraries, or paper details, emit clean structured A2UI cards/surfaces.",
    ui_description=(
        "Keep every surface tiny and flat: ONE Card > ONE Column > a few Text rows. "
        "Never nest a Card inside a Card. "
        "Use ONLY these components: Card, Column, Row, Text, and Image. Do not use "
        "Table or Heading (unsupported), or Buttons, actions, or forms. "
        "You may include one Image component if you have a public https URL for the image. "
        "Set the Image url to that exact https link. "
        "No markdown in text; use the usageHint property ('h1', 'h2', 'body') for headings and emphasis. "
        "Output ONLY the raw A2UI JSON array when returning cards — no prose, and never wrap it in "
        "<a2a_datapart_json> tags or 'kind'/'data'/'metadata' objects."
    ),
    include_schema=True,
    include_examples=True,
)

root_agent = Agent(
    model="gemini-2.5-flash",
    name="arxiv_sanity_agent",
    instruction=instruction,
    tools=[
        search_papers,
        get_similar_papers,
        bookmark_paper,
        get_user_library,
        summarize_paper,
        generate_graphical_abstract,
        browse_arxiv_taxonomy,
    ],
    after_model_callback=a2ui_callback,
)

from google.adk.apps import App

app = App(
    name="arxiv_sanity_agent",
    root_agent=root_agent,
)

