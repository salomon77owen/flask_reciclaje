# Proyecto Flask Reciclaje (Render Ready)

Este es un proyecto Flask listo para desplegar en Render.  
Incluye rutas / y /tips, templates y static.

## Ejecutar localmente

1. Crear entorno virtual:
   python -m venv venv
2. Activar:
   venv\Scripts\activate (Windows)
   source venv/bin/activate (Linux/Mac)
3. Instalar dependencias:
   pip install -r requirements.txt
4. Ejecutar:
   python app.py

## Desplegar en Render

1. Crear repositorio en GitHub y subir el proyecto.
2. Crear Web Service en Render y conectar el repo.
3. Build Command: pip install -r requirements.txt
4. Start Command: gunicorn app:app
