from fastapi import APIRouter, Depends, HTTPException, status, Form
from sqlalchemy.orm import Session
from datetime import timedelta
from typing import Annotated

from app.database import get_db
from app.schemas.user import Token
from app.crud.user import authenticate_user
from app.security.auth import create_access_token
from app.config import get_settings

settings = get_settings()
router = APIRouter(prefix="/auth", tags=["Autenticación"])


@router.post("/login", response_model=Token, summary="Iniciar sesión")
async def login(
    username: Annotated[str, Form(description="Nombre de usuario")],
    password: Annotated[str, Form(description="Contraseña")],
    db: Session = Depends(get_db)
):
    """
    Autentica un usuario y devuelve un token JWT.
    
    - **username**: Nombre de usuario registrado
    - **password**: Contraseña del usuario
    """
    user = authenticate_user(db, username, password)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Nombre de usuario o contraseña incorrectos",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.nombre_usuario},
        expires_delta=access_token_expires
    )
    
    return Token(access_token=access_token, token_type="bearer")
