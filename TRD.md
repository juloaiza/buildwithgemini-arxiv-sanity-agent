# Technical Requirements Document (TRD): ArXiv Sanity Preserver Agent

## 1. System Goal & Scope

The **ArXiv Sanity Preserver Agent** is a production-grade AI research assistant that empowers researchers to search, analyze, bookmark, and visually abstract computer science literature (`cs.CL`, `cs.AI`, `cs.CV`, `cs.LG`). It combines Gemini 2.5, Google ADK (Agent Development Kit), Google Cloud Firestore, Google Cloud Storage, and A2UI rich visual cards.

---

## 2. Tool Evaluation & Architectural Critique

We evaluated all candidate tools against latency, infrastructure complexity, reliability, and project requirements.

| Candidate Tool | Decision | Rationale & Critique |
| :--- | :--- | :--- |
| **Firestore** | **APPROVED** | Serverless, zero-maintenance document database for paper metadata and user bookmarks. <br>*Critique/Gotcha*: Project ID must be hardcoded as string literal `"qwiklabs-gcp-03-f29244129949"` because Agent Platform runtime injects a numeric project ID into `GOOGLE_CLOUD_PROJECT` at runtime, causing Firestore initialization failures. |
| **Cloud Storage (GCS)** | **APPROVED** | Hosts generated graphical abstracts. <br>*Critique/Gotcha*: Bucket (`gs://arxiv-sanity-media-...`) requires explicit public object read permissions (`allUsers:roles/storage.objectViewer`) so public HTTPS URLs render inside A2UI cards. |
| **Image Generation** | **APPROVED** | Uses `gemini-3.1-flash-lite-image` in global region to convert abstract text into visual diagrams uploaded to GCS. |
| **A2UI Rich Cards** | **APPROVED** | Uses `a2ui-agent-sdk` (v0.8 basic catalog) to output structured JSON cards for paper lists, reading libraries, and summaries instead of wall-of-text responses. |
| **RAG Engine** | **REJECTED** | Requires Vertex AI RAG Engine / Spanner instance provisioning which incurs high cost and potential permission allowlist blocks. Local TF-IDF cosine similarity over Firestore paper abstracts provides instant, zero-cost similarity ranking. |
| **Code Sandbox** | **REJECTED** | Unnecessary overhead for TF-IDF matrix math. In-memory Python standard library (`scikit-learn` / `math`) handles similarity calculations deterministically. |
| **FastAPI A2A Proxy** | **APPROVED** | Serves as the web bridge between browser chat UI and deployed A2A agent runtime. Handles ADC credential refresh seamlessly. |

---

## 3. Data Schemas

### 3.1 Firestore Collections

#### `papers` Collection
Document ID: arXiv Paper ID (e.g. `2403.12345`)
```json
{
  "id": "2403.12345",
  "title": "Gemini 1.5: Unlocking Multimodal Long-Context Understanding",
  "abstract": "We present Gemini 1.5, a highly compute-efficient multimodal model...",
  "authors": ["Gemini Team", "Google"],
  "categories": ["cs.CL", "cs.AI", "cs.CV"],
  "published_date": "2024-03-15",
  "pdf_url": "https://arxiv.org/pdf/2403.12345.pdf",
  "bookmark_count": 42
}
```

#### `user_bookmarks` Collection
Document ID: `{user_id}_{paper_id}`
```json
{
  "user_id": "web-user",
  "paper_id": "2403.12345",
  "bookmarked_at": "2026-08-20T21:45:00Z"
}
```

---

## 4. Agent Function Tools & Specification

The agent operates with 6 discrete function tools defined in `app/tools.py`:

1. `search_papers(query: str, category: str | None, max_results: int = 5)`: Filters Firestore papers using text substring matching and arXiv category tags.
2. `get_similar_papers(paper_id: str, top_k: int = 3)`: Ranks papers using TF-IDF vectorization and cosine distance over abstract text.
3. `bookmark_paper(user_id: str, paper_id: str)`: Executes Firestore transaction to record user bookmark and increment `bookmark_count`.
4. `get_user_library(user_id: str)`: Fetches saved reading list for the specified user.
5. `summarize_paper(paper_id: str)`: Produces a 3-bullet executive summary (Problem, Method, Results).
6. `generate_graphical_abstract(paper_id: str)`: Invokes `gemini-3.1-flash-lite-image` to generate a vector visual diagram, saves to public GCS, and returns the HTTPS link.

---

## 5. UI & A2UI Protocol Integration

- **A2UI Schema Manager**: Uses `A2uiSchemaManager` (v0.8) injected into `root_agent.instruction` to instruct Gemini to emit `beginRendering` and `surfaceUpdate` JSON blocks.
- **A2UI Callback**: `a2ui_callback` registered as `after_model_callback` in `app/agent.py`.
- **Frontend Renderer**: Custom lightweight JavaScript renderer in `frontend/static/index.html` parses `Card`, `Column`, `Row`, `Text`, `Divider`, `Image`, and `Icon` primitives.

---

## 6. Deployment Architecture

- **Agent Runtime**: Deployed via `agents-cli deploy --target agent_runtime` to Agent Engine.
- **IAM Binding**: Runtime Service Account granted `roles/datastore.user` and `roles/storage.objectAdmin`.
- **Frontend**: Containerized FastAPI service hosted on Google Cloud Run with `AGENT_ENGINE_RESOURCE_NAME` environment variable.
