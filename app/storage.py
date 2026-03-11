import os
from typing import List
from pathlib import Path

class StorageService:
    """
    Service for handling file system operations for markdown notes.
    """
    def __init__(self, storage_path: str = "storage"):
        self.storage_path = Path(storage_path)
        self.storage_path.mkdir(exist_ok=True)

    def save_note(self, filename: str, content: str) -> str:
        """
        Saves a markdown note to the storage directory.
        
        Args:
            filename: The name of the file to save.
            content: The markdown content of the note.
            
        Returns:
            The path to the saved file.
        """
        if not filename.endswith(".md"):
            filename += ".md"
        
        file_path = self.storage_path / filename
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(content)
        return str(file_path)

    def list_notes(self) -> List[str]:
        """
        Lists all markdown files in the storage directory.
        
        Returns:
            A list of filenames.
        """
        return [f.name for f in self.storage_path.glob("*.md")]

    def get_note_content(self, filename: str) -> str:
        """
        Retrieves the content of a markdown note.
        
        Args:
            filename: The name of the file to read.
            
        Returns:
            The content of the file.
            
        Raises:
            FileNotFoundError: If the file does not exist.
        """
        file_path = self.storage_path / filename
        if not file_path.exists():
            raise FileNotFoundError(f"Note '{filename}' not found.")
        
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()
