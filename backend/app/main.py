import sys
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Ensure backend/ is on sys.path when invoked from the repository root (e.g. Vercel)
_BACKEND_DIR = str(Path(__file__).resolve().parent.parent)
if _BACKEND_DIR not in sys.path:
    sys.path.insert(0, _BACKEND_DIR)

from app.api.v1.router import api_router
from app.core.config import settings

app = FastAPI(
    title=settings.PROJECT_NAME,
    version="1.0.0",
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix=settings.API_V1_STR)


@app.get("/")
async def root():
    return {
        "name": "TRUSTFLOW X",
        "tagline": "Every Project Has a Breaking Point. We Find It Before You Do.",
        "docs": "/docs",
    }


@app.get("/health", tags=["observability"])
async def health():
    return {"status": "ok", "service": "trustflow-x-api", "version": "1.0.0"}


@app.get("/health/database", tags=["observability"])
async def health_database():
    configured = bool(settings.DATABASE_URL or settings.SUPABASE_URL)
    return {
        "status": "configured" if configured else "unconfigured",
        "supabase_configured": bool(settings.SUPABASE_URL),
    }


@app.get("/health/ai", tags=["observability"])
async def health_ai():
    return {
        "status": "ready",
        "dna_engine": "dna-v1.0",
        "risk_engine": "provisional-v1.0",
        "recovery_orchestrator": "5-agent-deterministic-fallback",
    }


@app.get("/health/workers", tags=["observability"])
async def health_workers():
    return {
        "status": "ready",
        "mode": "in_process_async",
        "celery_configured": False,
    }
