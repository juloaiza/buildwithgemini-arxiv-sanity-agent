"""Firestore client helper with hardcoded project ID for Agent Platform compatibility."""

import os
from google.cloud import firestore

# Hardcoded project ID as required to avoid Agent Platform numeric project ID issue
PROJECT_ID = "qwiklabs-gcp-03-f29244129949"

_db_instance = None

def get_db() -> firestore.Client:
    """Returns a singleton Firestore client configured with the hardcoded project ID."""
    global _db_instance
    if _db_instance is None:
        _db_instance = firestore.Client(project=PROJECT_ID)
    return _db_instance
