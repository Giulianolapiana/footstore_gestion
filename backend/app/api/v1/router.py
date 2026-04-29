from fastapi import APIRouter

from app.modules.auth.router import router as auth_router
from app.modules.pagos.router import router as pagos_router
from app.modules.pedidos.router import router as pedidos_router
from app.modules.usuarios.router import router as usuarios_router

api_router = APIRouter()
api_router.include_router(auth_router)
api_router.include_router(usuarios_router)
api_router.include_router(pedidos_router)
api_router.include_router(pagos_router)
