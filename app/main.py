from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import engine, Base
from app.routers import users_router, auth_router
from app.config import get_settings

# Obtener configuración
settings = get_settings()

# Crear tablas en la base de datos
Base.metadata.create_all(bind=engine)

# Crear aplicación FastAPI
app = FastAPI(
    title="API REST - Gestión de Usuarios",
    version="1.0.0",
   
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # En producción, especificar dominios permitidos
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir routers
app.include_router(auth_router)
app.include_router(users_router)


@app.get("/", tags=["Root"])
async def root():
    """Endpoint raíz de la API"""
    return {
        "mensaje": "Bienvenido a la API REST de Gestión de Usuarios",
        "documentacion": "/docs",
        "version": "1.0.0"
    }


@app.get("/health", tags=["Health"])
async def health_check():
    """Verificar estado de la API"""
    return {"status": "ok", "message": "API funcionando correctamente"}
