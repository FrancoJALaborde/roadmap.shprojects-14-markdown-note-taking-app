# Markdown Note-taking App API

Project url: https://roadmap.sh/projects/markdown-note-taking-app

A professional, production-ready RESTful API for managing markdown notes, rendering them to HTML, and performing grammar checks. Built with Python 3.9+ and FastAPI.

## Features

-   **Save Notes**: Upload or provide markdown text to save it as a file.
-   **List Notes**: Retrieve a list of all saved markdown files.
-   **Render HTML**: Convert any saved markdown note into a beautifully rendered HTML version.
-   **Grammar Check**: Integrate with `language-tool-python` to check for grammar and spelling errors in your notes.
-   **RESTful API**: Clean and documented API using FastAPI and Swagger UI.
-   **Fully Tested**: Comprehensive unit and integration tests using `pytest`.

## Project Structure

```text
├── app/
│   ├── main.py          # Application entry point
│   ├── routes.py        # API endpoint definitions
│   ├── models.py        # Pydantic models for validation
│   ├── services.py      # Business logic (Markdown, Grammar)
│   └── storage.py       # File system operations
├── tests/
│   ├── test_api.py      # Integration tests
│   └── test_services.py # Unit tests
├── storage/             # Directory where notes are saved
├── requirements.txt     # Project dependencies
└── README.md            # Project documentation
```

## Getting Started

### Prerequisites

-   Python 3.9 or higher
-   Java (Required by `language-tool-python` for grammar checking)

### Installation

1.  **Clone the repository**:
    ```bash
    git clone <repository-url>
    cd roadmap.shprojects-14-markdown-note-taking-app
    ```

2.  **Create a virtual environment**:
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

### Running the Application

Start the FastAPI server using `uvicorn`:

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`. You can access the interactive Swagger documentation at `http://localhost:8000/docs`.

### Running Tests

Execute the test suite using `pytest`:

```bash
pytest
```

## API Endpoints

-   `POST /notes`: Save a new markdown note.
-   `GET /notes`: List all saved notes.
-   `GET /notes/{filename}/html`: Get the HTML version of a note.
-   `POST /notes/check-grammar`: Check the grammar of markdown text.

## Documentation and Best Practices

-   **Type Hinting**: All functions and methods are fully typed.
-   **Docstrings**: Detailed docstrings for all classes and functions.
-   **Validation**: Robust request/response validation using Pydantic.
-   **Service Layer**: Clear separation of concerns between API routes and business logic.
-   **Testing**: Automated tests ensure reliability and prevent regressions.
