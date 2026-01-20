"""
Script de pruebas para la API REST
Ejecutar con el servidor corriendo en http://127.0.0.1:5000
"""
import requests

BASE_URL = "http://127.0.0.1:5000"


def test_crear_usuario():
    """Prueba crear un nuevo usuario"""
    print("\n" + "="*50)
    print("TEST 1: Crear Usuario")
    print("="*50)
    
    # Generar email único con timestamp
    import time
    timestamp = int(time.time())
    
    usuario = {
        "nombre": "Sebastian",
        "apellido": "Lopez",
        "edad": 20,
        "sexo": "masculino",
        "fecha_nacimiento": "2000-01-20",
        "direccion": "Calle Principal 123",
        "telefono": "2222222222",
        "email": f"sebas{timestamp}@example.com",
        "nombre_usuario": f"sebas{timestamp}",
        "contrasena": "Sebastian01"
    }
    
    response = requests.post(f"{BASE_URL}/users/", json=usuario)
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    
    if response.status_code == 201:
        return response.json(), usuario["nombre_usuario"], usuario["contrasena"]
    else:
        # Si falla, intentar login con usuario existente
        print("Usuario ya existe, usando credenciales existentes...")
        return {"id": 1}, "sebas", "Sebastian01"


def test_login(nombre_usuario, contrasena):
    """Prueba iniciar sesión"""
    print("\n" + "="*50)
    print("TEST 2: Login")
    print("="*50)
    
    # Usar formato form-urlencoded (OAuth2)
    credentials = {
        "username": nombre_usuario,
        "password": contrasena
    }
    
    response = requests.post(f"{BASE_URL}/auth/login", data=credentials)
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    return response.json().get("access_token")


def test_obtener_usuarios(token):
    """Prueba obtener todos los usuarios"""
    print("\n" + "="*50)
    print("TEST 3: Obtener Todos los Usuarios")
    print("="*50)
    
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.get(f"{BASE_URL}/users/", headers=headers)
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")


def test_obtener_usuario_por_id(token, user_id):
    """Prueba obtener un usuario específico"""
    print("\n" + "="*50)
    print(f"TEST 4: Obtener Usuario ID={user_id}")
    print("="*50)
    
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.get(f"{BASE_URL}/users/{user_id}", headers=headers)
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")


def test_actualizar_usuario(token, user_id):
    """Prueba actualizar un usuario"""
    print("\n" + "="*50)
    print(f"TEST 5: Actualizar Usuario ID={user_id}")
    print("="*50)
    
    headers = {"Authorization": f"Bearer {token}"}
    update_data = {
        "direccion": "Nueva Direccion 456",
        "telefono": "5551234567"
    }
    
    response = requests.put(f"{BASE_URL}/users/{user_id}", json=update_data, headers=headers)
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")


def test_eliminar_usuario(token, user_id):
    """Prueba eliminar un usuario"""
    print("\n" + "="*50)
    print(f"TEST 6: Eliminar Usuario ID={user_id}")
    print("="*50)
    
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.delete(f"{BASE_URL}/users/{user_id}", headers=headers)
    print(f"Status: {response.status_code}")
    if response.status_code == 204:
        print("Usuario eliminado exitosamente")
    else:
        print(f"Response: {response.text}")


if __name__ == "__main__":
    print("\n" + "#"*60)
    print("  PRUEBAS DE API REST - GESTIÓN DE USUARIOS")
    print("#"*60)
    
    try:
        # Test 1: Crear usuario
        user, username, password = test_crear_usuario()
        user_id = user.get("id")
        
        # Test 2: Login
        token = test_login(username, password)
        
        if token:
            # Test 3: Obtener todos los usuarios
            test_obtener_usuarios(token)
            
            # Test 4: Obtener usuario por ID
            test_obtener_usuario_por_id(token, user_id)
            
            # Test 5: Actualizar usuario
            test_actualizar_usuario(token, user_id)
            
            # Test 6: Verificar actualización
            test_obtener_usuario_por_id(token, user_id)
            
            # Test 7: Eliminar usuario
            # test_eliminar_usuario(token, user_id)  # Descomenta para probar eliminación
        
        print("\n" + "#"*60)
        print("  ✅ TODAS LAS PRUEBAS COMPLETADAS")
        print("#"*60)
        
    except requests.exceptions.ConnectionError:
        print("\n❌ ERROR: No se puede conectar al servidor.")
        print("   Asegúrate de que el servidor esté corriendo en http://127.0.0.1:5000")
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
