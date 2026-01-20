# API REST - Gestión de Usuarios

API REST desarrollada con FastAPI y MySQL para la gestión de usuarios.

## 🚀 Requisitos

- Python 3.8+
- XAMPP (MySQL)
- pip

## 📦 Instalación

### 1. Crear y activar entorno virtual

```bash
python -m venv venv
venv\Scripts\activate  # Windows
```

### 2. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 3. Configurar base de datos

1. Iniciar XAMPP y activar MySQL
2. Abrir phpMyAdmin (http://localhost/phpmyadmin)
3. Crear la base de datos:

```sql
CREATE DATABASE api_usuarios CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

O ejecutar el script SQL incluido:
```bash
mysql -u root < crear_bd.sql
```

### 4. Configurar variables de entorno

1. Copiar el archivo de ejemplo:
```bash
cp .env.example .env
```

2. Editar `.env` con tus valores:
```env
DATABASE_URL=mysql+pymysql://root:@localhost:3306/api_usuarios
SECRET_KEY=tu_clave_secreta_aqui
GEMINI_API_KEY=tu_api_key_de_gemini
```

## ▶️ Ejecutar la API

### Opción 1: Usando el script (recomendado)
```bash
python run_server.py
```

### Opción 2: Usando uvicorn directamente
```bash
uvicorn app.main:app --host 127.0.0.1 --port 5000 --reload
```

La API estará disponible en: http://127.0.0.1:5000

## 📖 Documentación

- **Swagger UI**: http://127.0.0.1:5000/docs
- **ReDoc**: http://127.0.0.1:5000/redoc

## 🔐 Endpoints

### Autenticación

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| POST | `/auth/login` | Iniciar sesión y obtener token |

### Usuarios (requieren autenticación excepto crear)

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| POST | `/users/` | Crear nuevo usuario |
| GET | `/users/` | Obtener todos los usuarios |
| GET | `/users/{id}` | Obtener usuario por ID |
| PUT | `/users/{id}` | Actualizar usuario |
| DELETE | `/users/{id}` | Eliminar usuario |

## 📝 Ejemplo de uso

### 1. Crear un usuario

```bash
curl -X POST "http://127.0.0.1:5000/users/" \
  -H "Content-Type: application/json" \
  -d '{
    "nombre": "Juan",
    "apellido": "Pérez",
    "edad": 25,
    "sexo": "masculino",
    "fecha_nacimiento": "1999-01-15",
    "direccion": "Calle Principal 123",
    "telefono": "5551234567",
    "email": "juan@ejemplo.com",
    "nombre_usuario": "juanperez",
    "contrasena": "password123"
  }'
```

### 2. Iniciar sesión

```bash
curl -X POST "http://127.0.0.1:5000/auth/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=juanperez&password=password123"
```

### 3. Consultar usuarios (con token)

```bash
curl -X GET "http://127.0.0.1:5000/users/" \
  -H "Authorization: Bearer TU_TOKEN_AQUI"
```

## 🧪 Ejecutar Tests

El proyecto incluye un script de pruebas automatizadas:

```bash
python test_api.py
```

> **Nota**: El servidor debe estar corriendo antes de ejecutar los tests.

## 🔑 Variables de Entorno

| Variable | Descripción | Valor por defecto |
|----------|-------------|-------------------|
| DATABASE_URL | URL de conexión MySQL | mysql+pymysql://root:@localhost:3306/api_usuarios |
| SECRET_KEY | Clave secreta para JWT | (generada) |
| ALGORITHM | Algoritmo de encriptación | HS256 |
| ACCESS_TOKEN_EXPIRE_MINUTES | Duración del token | 30 |
| GEMINI_API_KEY | API Key de Gemini | (proporcionada) |

## 🛡️ Seguridad

- ✅ Contraseñas hasheadas con bcrypt
- ✅ Autenticación JWT
- ✅ Validación de datos con Pydantic
- ✅ CORS configurado
- ✅ Variables de entorno para secretos

## 📁 Estructura del Proyecto

```
apiRestPractica/
├── app/
│   ├── __init__.py
│   ├── main.py           # Punto de entrada
│   ├── config.py         # Configuración
│   ├── database.py       # Conexión BD
│   ├── models/           # Modelos SQLAlchemy
│   ├── schemas/          # Schemas Pydantic
│   ├── routers/          # Endpoints
│   ├── crud/             # Operaciones BD
│   └── security/         # Auth y passwords
├── .env.example          # Plantilla de variables
├── .gitignore            # Archivos ignorados por Git
├── crear_bd.sql          # Script para crear la BD
├── requirements.txt      # Dependencias
├── run_server.py         # Script para iniciar servidor
├── test_api.py           # Tests automatizados
└── README.md
```

## 👤 Autor

Desarrollado como proyecto de práctica para API REST con FastAPI.
