import socket
from settings import settings

from fastapi import APIRouter

info_router = APIRouter()


@info_router.get("/backend")
async def get_backend_info():
    """Get current backend info."""
    return {"backend": socket.gethostname()}


@info_router.get("/database")
async def get_database_info():
    """Get current database info."""
    return {"database": settings.DATABASE_ASYNC_URL}
