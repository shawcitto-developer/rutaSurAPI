# RutaSur Fleet & Service API

API RESTful para gestionar clientes, categorías de servicio, vehículos y órdenes de trabajo de un centro de servicio automotriz.
Evaluación Sumativa 4 – Programación Backend. Autor: [TU NOMBRE].

## Tecnologías
Python, Django, Django REST Framework, SimpleJWT (autenticación JWT), MySQL 8, PyMySQL y python-decouple.

## Requisitos
- Python 3.10 o superior
- MySQL Server 8 y MySQL Workbench
- Git

## Instalación paso a paso (PowerShell)

1. Clonar el repositorio y entrar a la carpeta:
   ```powershell
   git clone https://github.com/TU_USUARIO/rutaSurAPI.git
   cd rutaSurAPI
   ```
2. Crear y activar el entorno virtual:
   ```powershell
   py -m venv venv
   .\venv\Scripts\Activate.ps1
   ```
   Si PowerShell bloquea la activación: `Set-ExecutionPolicy RemoteSigned -Scope CurrentUser`
3. Instalar las dependencias:
   ```powershell
   python -m pip install -r requirements.txt
   ```
4. Crear el archivo `.env` a partir del ejemplo:
   ```powershell
   Copy-Item .env.example .env
   ```
   Abrir `.env` y completar `DB_PASSWORD` (contraseña de root de MySQL) y `SECRET_KEY`.
   Se puede generar una clave con:
   ```powershell
   python -c "import secrets; print(secrets.token_urlsafe(50))"
   ```
5. Cargar la base de datos (elegir una opción):

   **Opción A (rápida, ya trae los datos de prueba):** en MySQL Workbench ir a
   *Server → Data Import → Import from Self-Contained File*, elegir `rutasur_db.sql` y presionar *Start Import*.
   Si pide un esquema destino, elegir `rutasur_db`.

   **Opción B (desde cero):**
   ```sql
   CREATE DATABASE rutasur_db CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;
   ```
   ```powershell
   python manage.py migrate
   python cargar_datos.py
   python manage.py createsuperuser
   ```
6. Levantar el servidor:
   ```powershell
   python manage.py runserver
   ```
   La API queda en `http://127.0.0.1:8000/`

## Usuarios de prueba (incluidos en rutasur_db.sql)

| Usuario | Contraseña | Rol |
|---|---|---|
| shawcitto | Prueba2026 | Administrador: puede consultar, crear, editar y eliminar |
| tecnico | tec12345 | Usuario normal: puede consultar, crear y editar; DELETE responde 403 |

## Autenticación (JWT)

Obtener el token:
```
POST /api/token/
{"username": "shawcitto", "password": "Prueba2026"}
```
La respuesta trae `access` y `refresh`. En cada petición se envía el header:
```
Authorization: Bearer <access>
```
El token de acceso expira (ver `SIMPLE_JWT` en `settings.py`). Si vence, se pide uno nuevo en `/api/token/`.

## Endpoints

| Recurso | Ruta | Métodos |
|---|---|---|
| Clientes | `/api/clientes/` | GET, POST |
| Categorías de servicio | `/api/categorias/` | GET, POST |
| Vehículos | `/api/vehiculos/` | GET, POST |
| Órdenes de trabajo | `/api/ordenes/` | GET, POST |

Para consultar, actualizar o eliminar un registro: `/api/<recurso>/<id>/` con GET, PUT, PATCH o DELETE.
Filtro opcional en categorías: `/api/categorias/?activa=true`

Permisos: todos los endpoints exigen estar autenticado. Solo el administrador puede eliminar (DELETE).

Códigos HTTP usados: 200 (OK), 201 (creado), 204 (eliminado), 400 (datos inválidos), 401 (sin token o token vencido), 403 (sin permiso), 404 (no encontrado).

## Reglas de validación
- **Cliente:** el RUT no puede tener espacios y debe tener guion y dígito verificador (ej. `12345678-5`); correo y RUT únicos.
- **Vehículo:** año entre 1960 y 2027; patente en mayúsculas con al menos 6 caracteres alfanuméricos y única.
- **Orden de trabajo:** costo total mayor a 0; no se puede usar una categoría inactiva; no se puede dejar una orden en estado FINALIZADA con un diagnóstico de menos de 15 caracteres.
- No se pueden eliminar vehículos ni categorías que tengan órdenes asociadas (responde 400).

## Ejemplos de JSON

Cliente:
```json
{"rut": "11111111-1", "nombre": "Pedro Soto", "correo": "pedro@correo.cl", "telefono": "+56944444444"}
```
Categoría de servicio:
```json
{"nombre": "Cambio de Neumáticos", "descripcion": "Montaje y balanceo", "activa": true}
```
Vehículo:
```json
{"patente": "WXYZ99", "marca": "Suzuki", "modelo": "Swift", "anio": 2019, "propietario": 1}
```
Orden de trabajo:
```json
{"folio": "OT-0007", "vehiculo": 1, "categoria": 1, "diagnostico": "Revisión general", "costo_total": "45000", "estado": "INGRESADA"}
```
Estados válidos de una orden: `INGRESADA`, `EN_REPARACION`, `FINALIZADA`.

## Pruebas
La colección de Thunder Client está en `pruebas/RutaSur_API.json`. Para usarla:
1. En Thunder Client: *Collections → menú → Import*, y elegir el archivo.
2. Crear un entorno con una variable llamada `token` y pegar el `access` obtenido en el login.

## Estructura del proyecto
```
rutaSurAPI/
├── manage.py
├── requirements.txt
├── rutasur_db.sql
├── cargar_datos.py
├── .env.example
├── pruebas/RutaSur_API.json
├── rutaSurAPI/   (configuración: settings.py, urls.py)
└── taller/       (modelos, serializers, vistas, rutas y migraciones)
```