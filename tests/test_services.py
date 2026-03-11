import pytest
import shutil
import os
from app.storage import StorageService
from app.services import MarkdownService

def test_storage_service_save_and_get():
    # Setup temporary storage
    test_storage = "test_storage"
    service = StorageService(test_storage)
    
    filename = "test_note.md"
    content = "# Test Note\nThis is a test."
    
    # Save note
    path = service.save_note(filename, content)
    assert os.path.exists(path)
    
    # Get note content
    retrieved_content = service.get_note_content(filename)
    assert retrieved_content == content
    
    # Cleanup
    shutil.rmtree(test_storage)

def test_storage_service_list_notes():
    # Setup temporary storage
    test_storage = "test_storage_list"
    service = StorageService(test_storage)
    
    service.save_note("note1.md", "content1")
    service.save_note("note2.md", "content2")
    
    notes = service.list_notes()
    assert "note1.md" in notes
    assert "note2.md" in notes
    assert len(notes) == 2
    
    # Cleanup
    shutil.rmtree(test_storage)

def test_markdown_rendering():
    content = "# Hello World"
    html = MarkdownService.render_to_html(content)
    assert "<h1>Hello World</h1>" in html
