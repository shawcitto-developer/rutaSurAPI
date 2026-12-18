import os
from decimal import Decimal
 
import django
 
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "rutaSurAPI.settings")
django.setup()
 
from taller.models import Cliente, CategoriaServicio, Vehiculo, OrdenTrabajo
 
# --- 3 clientes ---
c1, _ = Cliente.objects.get_or_create(rut="18234567-9", defaults={
    "nombre": "Juan Pérez", "correo": "juan.perez@correo.cl", "telefono": "+56911111111"})
c2, _ = Cliente.objects.get_or_create(rut="12456789-0", defaults={
    "nombre": "María González", "correo": "maria.gonzalez@correo.cl", "telefono": "+56922222222"})
c3, _ = Cliente.objects.get_or_create(rut="16789012-1", defaults={
    "nombre": "Transportes Maule SpA", "correo": "contacto@transportesmaule.cl", "telefono": "+56933333333"})
 
# --- 3 categorías (2 activas y 1 inactiva) ---
cat1, _ = CategoriaServicio.objects.get_or_create(nombre="Mantención Preventiva", defaults={
    "descripcion": "Cambio de aceite, filtros y revisión general.", "activa": True})
cat2, _ = CategoriaServicio.objects.get_or_create(nombre="Frenos y Suspensión", defaults={
    "descripcion": "Revisión y reparación del sistema de frenos y suspensión.", "activa": True})
cat3, _ = CategoriaServicio.objects.get_or_create(nombre="Alineación Láser", defaults={
    "descripcion": "Servicio discontinuado por el taller.", "activa": False})
 
# --- 4 vehículos ---
v1, _ = Vehiculo.objects.get_or_create(patente="ABCD12", defaults={
    "marca": "Toyota", "modelo": "Yaris", "anio": 2018, "propietario": c1})
v2, _ = Vehiculo.objects.get_or_create(patente="GHJK34", defaults={
    "marca": "Chevrolet", "modelo": "Sail", "anio": 2020, "propietario": c1})
v3, _ = Vehiculo.objects.get_or_create(patente="PLMN56", defaults={
    "marca": "Hyundai", "modelo": "Accent", "anio": 2015, "propietario": c2})
v4, _ = Vehiculo.objects.get_or_create(patente="RSTU78", defaults={
    "marca": "Kia", "modelo": "Rio", "anio": 2022, "propietario": c3})
 
# --- 6 órdenes de trabajo (distintos estados) ---
ordenes = [
    ("OT-0001", v1, cat1, "", "35000", "INGRESADA"),
    ("OT-0002", v2, cat2, "Se detecta desgaste en pastillas delanteras.", "58000", "INGRESADA"),
    ("OT-0003", v3, cat1, "Cambio de aceite y filtro de aire en proceso.", "42000", "EN_REPARACION"),
    ("OT-0004", v4, cat2, "Rectificado de discos y cambio de pastillas.", "96000", "EN_REPARACION"),
    ("OT-0005", v1, cat2, "Cambio de pastillas traseras y purga de frenos completada.", "64000", "FINALIZADA"),
    ("OT-0006", v3, cat2, "Reemplazo de amortiguadores delanteros terminado y probado.", "120000", "FINALIZADA"),
]
for folio, veh, cat, diag, costo, estado in ordenes:
    OrdenTrabajo.objects.get_or_create(folio=folio, defaults={
        "vehiculo": veh, "categoria": cat, "diagnostico": diag,
        "costo_total": Decimal(costo), "estado": estado})
 
print("Clientes:", Cliente.objects.count())
print("Categorías:", CategoriaServicio.objects.count())
print("Vehículos:", Vehiculo.objects.count())
print("Órdenes:", OrdenTrabajo.objects.count())

