from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate, UserResponse
from app.crud import user as crud_user
from app.security.auth import get_current_user

router = APIRouter(prefix="/users", tags=["Usuarios"])


@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED, summary="Crear usuario")
async def create_user(
    user: UserCreate,
    db: Session = Depends(get_db)
):
    """
    Crea un nuevo usuario en el sistema.
    
    - **nombre**: Nombre del usuario (2-100 caracteres)
    - **apellido**: Apellido del usuario (2-100 caracteres)
    - **edad**: Edad del usuario (0-150)
    - **sexo**: masculino, femenino u otro
    - **fecha_nacimiento**: Fecha en formato YYYY-MM-DD
    - **direccion**: Dirección física (5-255 caracteres)
    - **telefono**: Número de teléfono (7-20 caracteres)
    - **email**: Correo electrónico válido y único
    - **nombre_usuario**: Nombre de usuario único (3-50 caracteres)
    - **contrasena**: Contraseña segura (mínimo 6 caracteres)
    """
    # Verificar si el email ya existe
    if crud_user.get_user_by_email(db, user.email):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El email ya está registrado"
        )
    
    # Verificar si el nombre de usuario ya existe
    if crud_user.get_user_by_username(db, user.nombre_usuario):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El nombre de usuario ya está en uso"
        )
    
    return crud_user.create_user(db, user)


@router.get("/", response_model=List[UserResponse], summary="Obtener todos los usuarios")
async def get_all_users(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Obtiene la lista de todos los usuarios registrados.
    
    **Requiere autenticación.**
    
    - **skip**: Número de registros a saltar (paginación)
    - **limit**: Número máximo de registros a devolver
    """
    return crud_user.get_users(db, skip=skip, limit=limit)


@router.get("/{user_id}", response_model=UserResponse, summary="Obtener usuario por ID")
async def get_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Obtiene un usuario específico por su ID.
    
    **Requiere autenticación.**
    """
    db_user = crud_user.get_user(db, user_id)
    
    if not db_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuario no encontrado"
        )
    
    return db_user


@router.put("/{user_id}", response_model=UserResponse, summary="Actualizar usuario")
async def update_user(
    user_id: int,
    user_update: UserUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Actualiza los datos de un usuario existente.
    
    **Requiere autenticación.**
    
    Solo se actualizan los campos proporcionados.
    """
    # Verificar si el usuario existe
    existing_user = crud_user.get_user(db, user_id)
    if not existing_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuario no encontrado"
        )
    
    # Verificar email único si se está actualizando
    if user_update.email:
        email_user = crud_user.get_user_by_email(db, user_update.email)
        if email_user and email_user.id != user_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="El email ya está registrado"
            )
    
    # Verificar nombre de usuario único si se está actualizando
    if user_update.nombre_usuario:
        username_user = crud_user.get_user_by_username(db, user_update.nombre_usuario)
        if username_user and username_user.id != user_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="El nombre de usuario ya está en uso"
            )
    
    updated_user = crud_user.update_user(db, user_id, user_update)
    
    return updated_user


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT, summary="Eliminar usuario")
async def delete_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Elimina un usuario del sistema.
    
    **Requiere autenticación.**
    """
    if not crud_user.delete_user(db, user_id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuario no encontrado"
        )
    
    return None
