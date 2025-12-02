from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .config import settings
from .api import sms_router, voice_router, admin_router

app = FastAPI(
    title="Community Connect AI",
    version="1.0.0",
    description="AI assistant for underserved communities via SMS & voice",
)

# CORS (admin frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.ADMIN_FRONTEND_URL],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include all routers
app.include_router(sms_router, prefix="/sms", tags=["SMS"])
app.include_router(voice_router, prefix="/voice", tags=["Voice"])
app.include_router(admin_router, prefix="/admin", tags=["Admin"])

# Health check
@app.get("/health")
async def health():
    return {"status": "ok"}
