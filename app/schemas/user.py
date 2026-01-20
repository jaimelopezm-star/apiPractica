from pydantic import BaseModel, EmailStr, Field
from datetime import date
from typing import Optional
from enum import Enum


class SexoEnum(str, Enum):
    masculino = "masculino"
    femenino = "femenino"
    otro = "otro"


class UserBase(BaseModel):
    """Schema base para usuario"""
    nombre: str = Field(..., min_length=2, max_length=100, description="Nombre del usuario")
    apellido: str = Field(..., min_length=2, max_length=100, description="Apellido del usuario")
    edad: int = Field(..., ge=0, le=150, description="Edad del usuario")
    sexo: SexoEnum = Field(..., description="Sexo del usuario")
    fecha_nacimiento: date = Field(..., description="Fecha de nacimiento")
    direccion: str = Field(..., min_length=5, max_length=255, description="Dirección del usuario")
    telefono: str = Field(..., min_length=7, max_length=20, description="Teléfono del usuario")
    email: EmailStr = Field(..., description="Correo electrónico")
    nombre_usuario: str = Field(..., min_length=3, max_length=50, description="Nombre de usuario único")


class UserCreate(UserBase):
    """Schema para crear un usuario"""
    contrasena: str = Field(..., min_length=6, max_length=100, description="Contraseña del usuario")


class UserUpdate(BaseModel):
    """Schema para actualizar un usuario (todos los campos opcionales)"""
    nombre: Optional[str] = Field(None, min_length=2, max_length=100)
    apellido: Optional[str] = Field(None, min_length=2, max_length=100)
    edad: Optional[int] = Field(None, ge=0, le=150)
    sexo: Optional[SexoEnum] = None
    fecha_nacimiento: Optional[date] = None
    direccion: Optional[str] = Field(None, min_length=5, max_length=255)
    telefono: Optional[str] = Field(None, min_length=7, max_length=20)
    email: Optional[EmailStr] = None
    nombre_usuario: Optional[str] = Field(None, min_length=3, max_length=50)
    contrasena: Optional[str] = Field(None, min_length=6, max_length=100)


class UserResponse(UserBase):
    """Schema para respuesta de usuario (sin contraseña)"""
    id: int
    
    class Config:
        from_attributes = True


class UserInDB(UserBase):
    """Schema para usuario en base de datos"""
    id: int
    contrasena: str
    
    class Config:
        from_attributes = True


# Schemas para autenticación
class Token(BaseModel):
    """Schema para token JWT"""
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    """Schema para datos del token"""
    nombre_usuario: Optional[str] = None


class LoginRequest(BaseModel):
    """Schema para solicitud de login"""
    nombre_usuario: str = Field(..., description="Nombre de usuario")
    contrasena: str = Field(..., description="Contraseña")
