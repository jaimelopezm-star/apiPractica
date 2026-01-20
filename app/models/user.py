from sqlalchemy import Column, Integer, String, Date, Enum
from app.database import Base
import enum


class SexoEnum(str, enum.Enum):
    masculino = "masculino"
    femenino = "femenino"
    otro = "otro"


class User(Base):
    """Modelo de Usuario para la base de datos"""
    
    __tablename__ = "usuarios"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    nombre = Column(String(100), nullable=False)
    apellido = Column(String(100), nullable=False)
    edad = Column(Integer, nullable=False)
    sexo = Column(Enum(SexoEnum), nullable=False)
    fecha_nacimiento = Column(Date, nullable=False)
    direccion = Column(String(255), nullable=False)
    telefono = Column(String(20), nullable=False)
    email = Column(String(100), unique=True, nullable=False, index=True)
    nombre_usuario = Column(String(50), unique=True, nullable=False, index=True)
    contrasena = Column(String(255), nullable=False)  # Almacena el hash, no texto plano
