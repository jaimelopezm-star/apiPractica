import os
import sys

# Cambiar al directorio del proyecto (donde está este script)
script_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(script_dir)
sys.path.insert(0, script_dir)

import uvicorn

if __name__ == "__main__":
    print("Iniciando servidor en http://127.0.0.1:5000")
    print("Documentación: http://127.0.0.1:5000/docs")
    uvicorn.run("app.main:app", host="127.0.0.1", port=5000, reload=False)
