from fastapi import APIRouter, HTTPException, Depends
from typing import List
from .models import NoteCreate, NoteResponse, GrammarCheckRequest, GrammarCheckResponse, HTMLResponse, GrammarMatch
from .storage import StorageService
from .services import MarkdownService, GrammarService

router = APIRouter()

# Dependency providers
def get_storage_service():
    return StorageService()

def get_grammar_service():
    return GrammarService()

@router.post("/notes", response_model=NoteResponse)
async def save_note(note: NoteCreate, storage: StorageService = Depends(get_storage_service)):
    """
    Saves a markdown note.
    """
    try:
        path = storage.save_note(note.filename, note.content)
        return NoteResponse(filename=note.filename, path=path)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/notes", response_model=List[str])
async def list_notes(storage: StorageService = Depends(get_storage_service)):
    """
    Lists all saved markdown notes.
    """
    return storage.list_notes()

@router.get("/notes/{filename}/html", response_model=HTMLResponse)
async def get_note_html(filename: str, storage: StorageService = Depends(get_storage_service)):
    """
    Returns the HTML version of a markdown note.
    """
    try:
        content = storage.get_note_content(filename)
        html = MarkdownService.render_to_html(content)
        return HTMLResponse(filename=filename, html=html)
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/notes/check-grammar", response_model=GrammarCheckResponse)
async def check_grammar(request: GrammarCheckRequest, grammar: GrammarService = Depends(get_grammar_service)):
    """
    Checks the grammar of the provided markdown text.
    """
    try:
        matches = grammar.check_grammar(request.content)
        # Convert to Pydantic models if necessary, or let FastAPI handle it if list of dicts
        return GrammarCheckResponse(matches=[GrammarMatch(**m) for m in matches])
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
