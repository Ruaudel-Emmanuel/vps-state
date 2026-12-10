"""Tests de validation des fichiers d'etat du VPS."""
import json
import os

import pytest

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_codeur_sent_is_valid_json():
    path = os.path.join(REPO_ROOT, "codeur-sent.json")
    assert os.path.exists(path), "codeur-sent.json manquant"
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    assert isinstance(data, dict)
    assert "sent" in data
    assert isinstance(data["sent"], list)
    assert all(isinstance(i, str) for i in data["sent"])


def test_no_secret_in_state_files():
    """Aucun fichier d'etat ne doit contenir de secret evident."""
    forbidden = ["token", "password", "api_key", "secret", "BEGIN PRIVATE KEY"]
    for fname in os.listdir(REPO_ROOT):
        if fname.endswith(".json"):
            with open(os.path.join(REPO_ROOT, fname), encoding="utf-8") as f:
                content = f.read().lower()
            for word in forbidden:
                assert word not in content, f"secret potentiel '{word}' dans {fname}"


def test_sent_ids_are_unique():
    with open(os.path.join(REPO_ROOT, "codeur-sent.json"), encoding="utf-8") as f:
        ids = json.load(f)["sent"]
    assert len(ids) == len(set(ids)), "IDs dupliques dans codeur-sent.json"
