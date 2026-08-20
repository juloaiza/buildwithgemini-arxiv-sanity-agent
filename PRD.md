# Product Requirements Document (PRD): ArXiv Sanity Preserver

**Status:** Draft  
**Target Audience:** Machine Learning & AI Researchers, Data Scientists, Academic Engineers  
**Inspired By:** [ArXiv Sanity Preserver](http://www.arxiv-sanity.com/)  

---

## 🎯 1. Executive Summary & Vision

The volume of scientific preprints published daily on arXiv has grown exponentially, making it virtually impossible for researchers to keep up with state-of-the-art literature manually. 

**ArXiv Sanity Preserver** is an intelligent web application and research assistant designed to tame this overwhelming flood of information. It enables researchers to:
- Browse and keep track of recent preprints in configurable arXiv categories.
- Search paper titles, abstracts, and author lists efficiently.
- Sort papers dynamically by semantic similarity to any paper of interest.
- Discover trending and popular papers based on community interest over configurable time windows.
- Maintain a personalized paper library.
- Receive tailored recommendations for both brand-new preprints and older foundational papers.

---

## 🛠️ 2. Core Functional Requirements

### 2.1 Configurable Ingestion Pipeline (`fetch_papers.py`)
- **arXiv API & OAI-PMH Harvester**: Automated fetching of recent papers based on user-configured arXiv category tags (e.g., `cs.CV`, `cs.AI`, `cs.CL`, `cs.LG`, `cs.NE`, `stat.ML`).
- **Data Extraction**: Extract and structure paper metadata:
  - arXiv ID, title, authors, abstract, publication date, primary/secondary categories, PDF links.
- **Scalability**: Ability to ingest and index 25,000+ papers over ~3+ years of publication history.

### 2.2 Search & Semantic Similarity Engine
- **Keyword Search**: Instant full-text search across titles, abstracts, and author lists.
- **Similarity Sorting**: Compute text embeddings / TF-IDF representations for paper abstracts and titles.
- **"Find Similar" Feature**: Given any paper $P$, rank all index papers by cosine similarity $S(P, P_i)$ to find closely related literature.

### 2.3 Popular & Trending Papers
- **Time-Window Filtering**: View top papers from the last 1 day, 3 days, 1 week, 1 month, 1 year, or all-time.
- **Popularity Signals**: Track community engagement, paper bookmark counts, or social/citation metrics to highlight high-impact publications.

### 2.4 Personal Library & Bookmarking
- **User Accounts**: Light authentication to manage user libraries.
- **Save / Library Management**: One-click bookmarking of papers into a user's personal reading list.

### 2.5 Personalized Recommendation Engine
- **Content-Based Filtering**: Build a user profile vector $V_u$ representing the centroid of all papers saved in the user's library.
- **Recommendation Scoring**: Rank unread papers (both new releases and historical archive) by similarity score $Sim(V_u, V_{paper})$.

### 2.6 Agentic AI Integration (Build with Gemini / ADK)
- **Natural Language Research Assistant**: Query papers using conversational language (e.g., *"What are the top 3 vision-language model papers published this week?"*).
- **Interactive A2UI Cards**: Render rich paper cards displaying key contributions, author info, direct PDF links, and interactive buttons (`[Add to Library]`, `[Find Similar]`).
- **Automatic Paper Summarization**: Generate concise 3-bullet executive summaries of complex abstracts on demand.

---

## 📐 3. System Architecture & Tech Stack

| Layer | Component / Tech | Role |
|---|---|---|
| **Ingestion Pipeline** | Python (`fetch_papers.py`), `arxiv` API / OAI-PMH | Periodically pulls & parses preprints |
| **Database & Vector Index** | Firestore / Vertex AI Vector Search / SQLite | Stores paper metadata, user libraries & vector embeddings |
| **Agent Core** | ADK (Agent Development Kit) & Gemini 3.6 Flash | Handles natural language queries, recommendation ranking & tool calls |
| **UI Rendering** | A2UI (Agent-to-User Interface) + Web Frontend | Renders paper cards, search interface & library management |
| **Deployment** | FastAPI Proxy on Cloud Run / Agent Platform | Containerized backend hosting the web server & agent |

---

## 📅 4. Implementation Roadmap

### Phase 1: Ingestion & Vector Indexing
- Build `fetch_papers.py` to target selected arXiv categories.
- Store paper metadata and generate vector embeddings for abstracts.

### Phase 2: Web App & Search/Similarity Engine
- Build search API and similarity ranking endpoint.
- Implement user library bookmarking and content-based recommendation logic.

### Phase 3: Gemini ADK Agent Integration
- Define ADK tools (`search_papers`, `get_similar_papers`, `add_to_library`, `get_recommendations`).
- Enable rich A2UI paper card rendering.

### Phase 4: Production Deployment
- Package as FastAPI service and deploy to Cloud Run.

---

## 📊 5. Success Metrics
- **Ingestion Reliability**: 100% of target category arXiv preprints ingested daily without error.
- **Search Latency**: Sub-500ms response time for keyword and similarity queries.
- **Recommendation Accuracy**: High click-through / save rate on recommended papers.
