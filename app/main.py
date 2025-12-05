"""FastAPI Main Application"""
import sys
from pathlib import Path

# Proje root dizinini Python path'e ekle
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1.router import api_router

# FastAPI uygulaması oluştur
app = FastAPI(
    title="CRM Backend API",
    description="Profesyonel CRM Yönetim Sistemi - Bireysel ve Kurumsal Müşteri Yönetimi",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc",
    openapi_url="/api/openapi.json"
)

# CORS middleware - Tüm kaynaklara açık
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Tüm originlere izin ver
    allow_credentials=True,
    allow_methods=["*"],  # Tüm HTTP metodlarına izin ver (GET, POST, PUT, DELETE, etc.)
    allow_headers=["*"],  # Tüm header'lara izin ver
    expose_headers=["*"],  # Tüm header'ları client'a göster
)


# Health check endpoint
@app.get("/", tags=["Health"])
async def root():
    """API sağlık kontrolü"""
    return {
        "status": "healthy",
        "service": "CRM Backend API",
        "version": "1.0.0"
    }


@app.get("/health", tags=["Health"])
async def health_check():
    """Detaylı sağlık kontrolü"""
    return {
        "status": "healthy",
        "database": "in-memory",
        "version": "1.0.0"
    }


# API v1 router'ını ekle
app.include_router(api_router, prefix="/api/v1")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
