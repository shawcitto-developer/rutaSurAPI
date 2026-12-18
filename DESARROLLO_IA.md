# Registro de uso de IA en el desarrollo

## Herramientas utilizadas
- Claude (Anthropic), en el chat de claude.ai: apoyo principal durante todo el desarrollo.
- GitHub Copilot (chat de VS Code): consultas puntuales para entender el código.

## Para qué se usó
- Resumir y ordenar las instrucciones de la evaluación, que me llegaron como un audio del profesor (transcrito a texto).
- Armar la lista de tareas y un manual paso a paso (instalación, configuración y comandos).
- Generar el código base del proyecto: los 4 modelos, los serializers con las validaciones, las vistas (ModelViewSet), las rutas, la configuración de JWT y el script `cargar_datos.py` con los datos mínimos.
- Resolver errores que me aparecieron mientras trabajaba (entorno virtual en Windows, conexión a MySQL, token JWT vencido, URL o método incorrecto en las pruebas).
- Preparar la documentación (README), la exportación de la base de datos, la subida a GitHub y el guion del video.

## Prompts principales
1. Envié la transcripción del audio del profesor con la palabra "instrucciones :" y pedí que me las ordenara.
2. "Lista de todo lo que habria que hacer"
3. "podrias devolverme un word como este, enseñandome e explicando cada cosa que hacer o lo mas facil, me pasas todos los comandos, y namas dps el guion y lo grabamos"
4. "puedes dejarme todo claro e explicado para hacerlo mañana en la mañana desde los pasos exportacion subirlo a git guion"

## Recomendaciones de seguridad sugeridas y aplicadas
- Las claves (SECRET_KEY y datos de la base de datos) están fuera del código, en un archivo `.env`, y se entrega un `.env.example` sin datos reales.
- El archivo `.env` y el entorno virtual están excluidos del repositorio con `.gitignore`.
- Autenticación con JWT: todos los endpoints exigen token válido; el token de acceso tiene expiración configurada en `SIMPLE_JWT` (en producción se recomienda un valor corto).
- Permisos por rol: cualquier usuario autenticado puede consultar, crear y editar, pero solo el administrador puede eliminar.
- Validación de datos en el servidor (serializers) con mensajes de error descriptivos y códigos HTTP correctos.
- Las eliminaciones están protegidas: no se pueden borrar vehículos ni categorías que tengan órdenes asociadas.
- Contraseñas de prueba distintas de las personales en la base de datos y en la colección de pruebas exportada.
- Pendiente para producción: `DEBUG=False` y configurar `ALLOWED_HOSTS`.

## Qué revisé, probé o corregí yo
- Instalé el entorno y ejecuté cada paso en mi equipo (Windows, PowerShell, VS Code, MySQL Workbench).
- Probé los endpoints en Thunder Client: CRUD completo de las 4 tablas, los casos de error 400 por cada regla de validación y los 404.
- Corregí problemas de mis pruebas: URL equivocada, método HTTP incorrecto, id inexistente, token vencido y usuario incorrecto en el login.
- Verifiqué en MySQL Workbench que los datos mínimos estuvieran cargados (3 clientes, 3 categorías, 4 vehículos y 6 órdenes).
- Cambié las contraseñas por unas de prueba antes de exportar la base de datos y la colección.