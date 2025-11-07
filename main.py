# main.py
# Changes: Added English router inclusion.
from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import RedirectResponse, HTMLResponse
import uvicorn
from app.voice_agent.views import router as hindi_router  # Renamed for clarity
from app.english_voice_agent.views import router as english_router  # New

app = FastAPI(title="Voice Agent API", description="Speech-to-Speech API with Streaming Comparison")

# CORS for browser
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, restrict to your domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(hindi_router)
app.include_router(english_router)  # New: English agent at /english_voice_agent

# Health check for production
@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)