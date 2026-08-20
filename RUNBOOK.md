# Operational Runbook: ArXiv Sanity Preserver Agent

This runbook provides step-by-step operational instructions for developing, testing, deploying, and troubleshooting the **ArXiv Sanity Preserver Agent**.

---

## 📌 1. System Overview & Architecture

The ArXiv Sanity Preserver Agent is an AI research assistant built on Google ADK and Gemini, backed by Google Cloud Firestore and Cloud Storage.

```
 +-------------------------------------------------------------------------+
 |                            User Interface                              |
 |   - Web Chat Frontend: http://localhost:8080 or Cloud Run              |
 |   - ADK Playground: agents-cli playground                              |
 +------------------------------------+------------------------------------+
                                      |
                                      v
 +------------------------------------+------------------------------------+
 |                       FastAPI A2A Proxy Service                         |
 +------------------------------------+------------------------------------+
                                      |
                                      v
 +------------------------------------+------------------------------------+
 |                   ArXiv Sanity Agent (Gemini 2.5)                       |
 |    - A2UI v0.8 Rich Card Renderer                                       |
 |    - Tools: search, similarity, bookmark, summarize, image-gen          |
 +------------------+------------------+-------------------+----------------+
                    |                  |                   |
                    v                  v                   v
           +-----------------+ +----------------+ +------------------+
           |  Firestore DB   | | Cloud Storage  | |    arXiv API     |
           | (papers,        | | (gs://...      | | (Live preprints |
           |  bookmarks)     | |  media bucket) | |  harvester)     |
           +-----------------+ +----------------+ +------------------+
```

---

## 🛠️ 2. Environment Setup & Prerequisites

### Required Environment Variables
- `PROJECT_ID`: `"qwiklabs-gcp-03-f29244129949"`
- `LOCATION`: `"us-central1"`
- `BUCKET_NAME`: `"arxiv-sanity-media-qwiklabs-gcp-03-f29244129949"`

### GCP Authorization Checklist
Ensure your environment is logged into Google Cloud with active credentials:
```bash
gcloud auth login
gcloud auth application-default login
gcloud config set project qwiklabs-gcp-03-f29244129949
```

---

## 📥 3. Ingestion Pipeline (`fetch_papers.py`)

The ingestion pipeline fetches preprints from the arXiv API and updates Firestore.

### Running Ingestion & Seeding
From the `arxiv-sanity-agent` root directory:
```bash
cd /config/Desktop/BuildWithGemini/arxiv-sanity-agent
python3 fetch_papers.py
```

**Expected Output:**
- Connects to Firestore project `qwiklabs-gcp-03-f29244129949`.
- Inserts/merges baseline papers (e.g., `Gemini 1.5`, `Attention Is All You Need`, `A2UI`).
- Queries live arXiv categories (`cs.CL`, `cs.AI`, `cs.CV`, `cs.LG`) and ingests recent submissions.

---

## 🚀 4. Running the Application Locally

### Option A: Running ADK Playground (Dev UI)
To test agent behavior and A2UI card rendering locally:
```bash
cd /config/Desktop/BuildWithGemini/arxiv-sanity-agent
agents-cli playground
```
- Open the printed URL (usually `http://localhost:8080`).
- **Important**: Turn **Token Streaming OFF** in the gear settings menu so A2UI cards render instead of raw JSON streams.

### Option B: Running the FastAPI Proxy & Chat Web UI
To run the full custom frontend interface:
```bash
cd /config/Desktop/BuildWithGemini/arxiv-sanity-agent/frontend
pip install -r requirements.txt
export AGENT_ENGINE_RESOURCE_NAME="projects/qwiklabs-gcp-03-f29244129949/locations/us-central1/reasoningEngines/<id>"
python3 main.py
```
- Open `http://localhost:8080` in your browser.

---

## 🧪 5. Verification & Testing Playbook

Run the following test queries to verify all core agent capabilities:

| Test Scenario | Sample Prompt | Expected Output |
| :--- | :--- | :--- |
| **Keyword Search** | *"Find recent vision-language papers in cs.CV"* | A2UI Card displaying paper titles, author lists, category tags, and PDF links. |
| **Paper Similarity** | *"Find papers similar to 2403.12345"* | Ranked list of papers sorted by TF-IDF cosine similarity score. |
| **Bookmarking** | *"Save paper 2403.12345 to my reading library"* | Confirmation message + incremented `bookmark_count` in Firestore `user_bookmarks`. |
| **Personal Library** | *"Show my saved reading list"* | List of user's bookmarked papers fetched from Firestore. |
| **Summarization** | *"Summarize paper 2403.12345"* | 3-bullet executive summary covering Problem, Methodology, and Findings. |
| **Graphical Abstract** | *"Generate a visual diagram for paper 2403.12345"* | Generates image via `gemini-3.1-flash-lite-image`, uploads to GCS, and displays image in A2UI card. |

---

## ☁️ 6. Cloud Deployment Playbook

### Step 1: Deploy Agent to Agent Platform (Agent Runtime)
```bash
cd /config/Desktop/BuildWithGemini/arxiv-sanity-agent
agents-cli deploy --target agent_runtime
```
Save the returned reasoningEngine resource name (e.g. `projects/.../locations/us-central1/reasoningEngines/123456789`).

### Step 2: Grant Deployed Service Account IAM Roles
The deployed runtime service account needs Firestore and Cloud Storage permissions:
```bash
# Retrieve the service account from deployment_metadata.json
SA_EMAIL=$(jq -r '.service_account' deployment_metadata.json)

# Grant Firestore user role
gcloud projects add-iam-policy-binding qwiklabs-gcp-03-f29244129949 \
  --member="serviceAccount:${SA_EMAIL}" \
  --role="roles/datastore.user"

# Grant Cloud Storage Admin role on the media bucket
gcloud storage buckets add-iam-policy-binding gs://arxiv-sanity-media-qwiklabs-gcp-03-f29244129949 \
  --member="serviceAccount:${SA_EMAIL}" \
  --role="roles/storage.objectAdmin"
```

### Step 3: Deploy Frontend to Cloud Run
```bash
cd /config/Desktop/BuildWithGemini/arxiv-sanity-agent/frontend
gcloud run deploy arxiv-sanity-frontend \
  --source . \
  --region us-central1 \
  --allow-unauthenticated \
  --set-env-vars AGENT_ENGINE_RESOURCE_NAME="<REASONING_ENGINE_RESOURCE_NAME>",AGENT_DIRECTORY="app"
```

---

## ⚡ 7. Troubleshooting Guide

| Issue / Symptom | Root Cause | Fix / Mitigation |
| :--- | :--- | :--- |
| **`404 The database (default) does not exist`** | Firestore default database not provisioned in GCP project. | Run `gcloud firestore databases create --location=us-central1` to initialize Native Firestore. |
| **Deployed agent returns empty Firestore queries** | Runtime Service Account lacks Firestore permissions. | Grant `roles/datastore.user` to the deployed service account (see Section 6). |
| **`GOOGLE_CLOUD_PROJECT` returns numeric ID after deploy** | Agent Platform runtime sets numeric project number instead of string ID. | Ensure `PROJECT_ID` is hardcoded as string `"qwiklabs-gcp-03-f29244129949"` in `firestore_client.py` and `tools.py`. |
| **A2UI cards show as raw JSON text** | Token streaming enabled in Playground, or missing `after_model_callback`. | Disable Token Streaming in Playground settings, or verify `after_model_callback=a2ui_callback` in `app/agent.py`. |
| **Broken image icon in A2UI card** | Image URL is not a public `https://` link. | Ensure generated images are uploaded to public GCS bucket (`allUsers` has `roles/storage.objectViewer`) and full HTTPS URL is returned. |
