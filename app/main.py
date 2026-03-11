from fastapi import FastAPI
from .routes import router

app = FastAPI(
    title="Markdown Note-taking App API",
    description="An API for managing markdown notes, rendering them to HTML, and checking grammar.",
    version="1.0.0"
)

# Include the routes
app.include_router(router)

@app.get("/")
async def root():
    """
    Root endpoint providing basic API information.
    """
    return {
        "message": "Welcome to the Markdown Note-taking App API",
        "docs": "/docs",
        "version": "1.0.0"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
