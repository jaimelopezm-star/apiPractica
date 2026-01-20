from sqlalchemy.orm import Session
from typing import List, Optional

from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate
from app.security.password import hash_password, verify_password


def get_user(db: Session, user_id: int) -> Optional[User]:
    """Obtiene un usuario por su ID"""
    return db.query(User).filter(User.id == user_id).first()


def get_user_by_email(db: Session, email: str) -> Optional[User]:
    """Obtiene un usuario por su email"""
    return db.query(User).filter(User.email == email).first()


def get_user_by_username(db: Session, nombre_usuario: str) -> Optional[User]:
    """Obtiene un usuario por su nombre de usuario"""
    return db.query(User).filter(User.nombre_usuario == nombre_usuario).first()


def get_users(db: Session, skip: int = 0, limit: int = 100) -> List[User]:
    """Obtiene lista de usuarios con paginación"""
    return db.query(User).offset(skip).limit(limit).all()


def create_user(db: Session, user: UserCreate) -> User:
    """
    Crea un nuevo usuario.
    La contraseña se hashea antes de almacenarla.
    """
    hashed_password = hash_password(user.contrasena)
    
    db_user = User(
        nombre=user.nombre,
        apellido=user.apellido,
        edad=user.edad,
        sexo=user.sexo,
        fecha_nacimiento=user.fecha_nacimiento,
        direccion=user.direccion,
        telefono=user.telefono,
        email=user.email,
        nombre_usuario=user.nombre_usuario,
        contrasena=hashed_password
    )
    
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    
    return db_user


def update_user(db: Session, user_id: int, user_update: UserUpdate) -> Optional[User]:
    """
    Actualiza un usuario existente.
    Solo actualiza los campos proporcionados.
    """
    db_user = get_user(db, user_id)
    
    if not db_user:
        return None
    
    update_data = user_update.model_dump(exclude_unset=True)
    
    # Si se actualiza la contraseña, hashearla
    if "contrasena" in update_data:
        update_data["contrasena"] = hash_password(update_data["contrasena"])
    
    for field, value in update_data.items():
        setattr(db_user, field, value)
    
    db.commit()
    db.refresh(db_user)
    
    return db_user


def delete_user(db: Session, user_id: int) -> bool:
    """Elimina un usuario por su ID"""
    db_user = get_user(db, user_id)
    
    if not db_user:
        return False
    
    db.delete(db_user)
    db.commit()
    
    return True


def authenticate_user(db: Session, nombre_usuario: str, contrasena: str) -> Optional[User]:
    """
    Autentica un usuario verificando su contraseña.
    
    Returns:
        Usuario si las credenciales son válidas, None si no
    """
    user = get_user_by_username(db, nombre_usuario)
    
    if not user:
        return None
    
    if not verify_password(contrasena, user.contrasena):
        return None
    
    return user
