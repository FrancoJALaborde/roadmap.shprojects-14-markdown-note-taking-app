from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional

class NoteCreate(BaseModel):
    """
    Model for creating a new note.
    """
    filename: str = Field(..., description="The name of the file (e.g., 'my-note.md')")
    content: str = Field(..., description="The markdown content of the note")

class NoteResponse(BaseModel):
    """
    Model for note information response.
    """
    filename: str
    path: str

class GrammarCheckRequest(BaseModel):
    """
    Model for grammar check request.
    """
    content: str = Field(..., description="The markdown content to check for grammar")

class GrammarMatch(BaseModel):
    """
    Model for a single grammar check result.
    """
    message: str
    short_message: str
    replacements: List[str]
    offset: int
    length: int
    context: str
    rule_id: str
    category: str
    rule_issue_type: str

class GrammarCheckResponse(BaseModel):
    """
    Model for grammar check response.
    """
    matches: List[GrammarMatch]

class HTMLResponse(BaseModel):
    """
    Model for HTML rendered content.
    """
    filename: str
    html: str
