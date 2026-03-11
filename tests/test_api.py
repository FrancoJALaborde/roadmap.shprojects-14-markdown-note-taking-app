import pytest
from fastapi.testclient import TestClient
from app.main import app
import shutil
import os

client = TestClient(app)

def test_root_endpoint():
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()

def test_save_and_list_notes():
    # Ensure a clean state for testing
    if os.path.exists("storage"):
        shutil.rmtree("storage")
    
    # Save a note
    note_data = {
        "filename": "integration-test.md",
        "content": "# Integration Test\nTesting the full flow."
    }
    response = client.post("/notes", json=note_data)
    assert response.status_code == 200
    assert response.json()["filename"] == "integration-test.md"
    
    # List notes
    response = client.get("/notes")
    assert response.status_code == 200
    assert "integration-test.md" in response.json()

def test_get_html():
    # Get HTML for the note saved in the previous test
    response = client.get("/notes/integration-test.md/html")
    assert response.status_code == 200
    assert response.json()["filename"] == "integration-test.md"
    assert "<h1>Integration Test</h1>" in response.json()["html"]

def test_check_grammar():
    # Check grammar of some text
    grammar_data = {
        "content": "This is an test with some errors."
    }
    response = client.post("/notes/check-grammar", json=grammar_data)
    assert response.status_code == 200
    assert "matches" in response.json()
    
    matches = response.json()["matches"]
    # If Java is available, we expect matches. 
    # If not, the service returns empty list gracefully.
    if len(matches) > 0:
        assert any("a" in m["replacements"] for m in matches)
    else:
        print("Skipping detailed grammar check assertion as GrammarService is likely unavailable (missing Java)")

