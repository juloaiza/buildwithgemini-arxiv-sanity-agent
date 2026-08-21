"""Ingestion and seed script for ArXiv Sanity Preserver."""

import os
import sys
import datetime
import arxiv
from google.cloud import firestore

PROJECT_ID = "qwiklabs-gcp-03-f29244129949"

SAMPLE_PAPERS = [
    {
        "arxiv_id": "2403.12345",
        "title": "Gemini 1.5: Unlocking Multimodal Long-Context Understanding",
        "authors": ["Gemini Team", "Google"],
        "abstract": "We present Gemini 1.5 Pro, a highly compute-efficient multimodal model capable of processing up to 1 million tokens in context across text, code, audio, and video modalities.",
        "categories": ["cs.CL", "cs.AI", "cs.CV"],
        "published_date": datetime.datetime(2024, 3, 15, tzinfo=datetime.timezone.utc),
        "pdf_url": "https://arxiv.org/pdf/2403.12345.pdf",
        "bookmark_count": 12,
    },
    {
        "arxiv_id": "2402.09876",
        "title": "Attention Is All You Need: Modern Transformer Architectural Evolution",
        "authors": ["Ashish Vaswani", "Noam Shazeer", "Niki Parmar"],
        "abstract": "A review of foundational transformer architectures and attention mechanisms in deep learning for natural language processing and computer vision.",
        "categories": ["cs.CL", "cs.LG"],
        "published_date": datetime.datetime(2024, 2, 10, tzinfo=datetime.timezone.utc),
        "pdf_url": "https://arxiv.org/pdf/2402.09876.pdf",
        "bookmark_count": 45,
    },
    {
        "arxiv_id": "2401.05432",
        "title": "Scaling Laws for Agentic AI Reasoning Systems",
        "authors": ["Alice Smith", "Bob Jones", "Carol Davis"],
        "abstract": "We analyze empirical scaling laws in multi-agent orchestration, function tool usage, and iterative reasoning loops in autonomous AI systems.",
        "categories": ["cs.AI", "cs.MA", "cs.LG"],
        "published_date": datetime.datetime(2024, 1, 20, tzinfo=datetime.timezone.utc),
        "pdf_url": "https://arxiv.org/pdf/2401.05432.pdf",
        "bookmark_count": 28,
    },
    {
        "arxiv_id": "2404.01111",
        "title": "Agent Development Kit: Architecture for Production GenAI Workflows",
        "authors": ["Google Cloud AI Team"],
        "abstract": "We introduce the Agent Development Kit (ADK) framework for building, testing, evaluating, and deploying production-grade AI agent applications.",
        "categories": ["cs.AI", "cs.SE"],
        "published_date": datetime.datetime(2024, 4, 1, tzinfo=datetime.timezone.utc),
        "pdf_url": "https://arxiv.org/pdf/2404.01111.pdf",
        "bookmark_count": 30,
    },
    {
        "arxiv_id": "2405.02222",
        "title": "A2UI: Agent-to-User Interfaces for Structured Graphical Web Components",
        "authors": ["A2UI Working Group"],
        "abstract": "A protocol and component library for AI agents to emit dynamic user interface components including cards, columns, rows, and media.",
        "categories": ["cs.HC", "cs.AI"],
        "published_date": datetime.datetime(2024, 5, 10, tzinfo=datetime.timezone.utc),
        "pdf_url": "https://arxiv.org/pdf/2405.02222.pdf",
        "bookmark_count": 18,
    }
]

def fetch_and_seed_papers(limit_per_cat: int = 5):
    """Seed sample papers and fetch recent papers from arXiv API into Firestore."""
    db = firestore.Client(project=PROJECT_ID)
    papers_ref = db.collection("papers")

    print(f"Connecting to Firestore project: {PROJECT_ID}")
    
    # 1. Seed baseline sample papers
    print("Seeding baseline papers...")
    for paper in SAMPLE_PAPERS:
        doc_ref = papers_ref.document(paper["arxiv_id"])
        doc_ref.set(paper, merge=True)
        print(f"  ✓ Seeded paper: [{paper['arxiv_id']}] {paper['title']}")

    # 2. Query arXiv API for additional recent papers across expanded taxonomy
    categories = [
        "cat:cs.CL", "cat:cs.AI", "cat:cs.CV", "cat:cs.LG", "cat:cs.RO",
        "cat:cs.HC", "cat:cs.CR", "cat:cs.NE", "cat:eess.IV", "cat:eess.AS", "cat:stat.ML"
    ]
    query_str = " OR ".join(categories)
    print(f"Querying arXiv API: '{query_str}' ...")
    
    try:
        client = arxiv.Client()
        search = arxiv.Search(
            query=query_str,
            max_results=limit_per_cat * 2,
            sort_by=arxiv.SortCriterion.SubmittedDate,
            sort_order=arxiv.SortOrder.Descending
        )
        
        fetched_count = 0
        for result in client.results(search):
            arxiv_id = result.entry_id.split("/")[-1].split("v")[0]
            doc_data = {
                "arxiv_id": arxiv_id,
                "title": result.title.replace("\n", " ").strip(),
                "authors": [a.name for a in result.authors],
                "abstract": result.summary.replace("\n", " ").strip(),
                "categories": result.categories,
                "published_date": result.published,
                "pdf_url": result.pdf_url,
                "bookmark_count": 0,
            }
            papers_ref.document(arxiv_id).set(doc_data, merge=True)
            print(f"  ✓ Ingested arXiv paper: [{arxiv_id}] {doc_data['title'][:60]}...")
            fetched_count += 1
        print(f"Successfully fetched and saved {fetched_count} additional papers from arXiv.")
    except Exception as e:
        print(f"Notice: Could not fetch from live arXiv API ({e}). Baseline sample papers seeded successfully.")

if __name__ == "__main__":
    fetch_and_seed_papers()
