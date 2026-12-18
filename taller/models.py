from django.db import models
 
 
class Cliente(models.Model):
    rut = models.CharField(max_length=12, unique=True)
    nombre = models.CharField(max_length=100)
    correo = models.EmailField(unique=True)
    telefono = models.CharField(max_length=20)
 
    def __str__(self):
        return f"{self.nombre} ({self.rut})"
 
 
class CategoriaServicio(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField()
    activa = models.BooleanField(default=True)
 
    def __str__(self):
        return self.nombre
 
 
class Vehiculo(models.Model):
    patente = models.CharField(max_length=10, unique=True)
    marca = models.CharField(max_length=50)
    modelo = models.CharField(max_length=50)
    anio = models.IntegerField()
    propietario = models.ForeignKey(
        Cliente, on_delete=models.CASCADE, related_name="vehiculos"
    )
 
    def __str__(self):
        return self.patente
 
 
class OrdenTrabajo(models.Model):
    ESTADOS = [
        ("INGRESADA", "Ingresada"),
        ("EN_REPARACION", "En reparación"),
        ("FINALIZADA", "Finalizada"),
    ]
 
    folio = models.CharField(max_length=20, unique=True)
    vehiculo = models.ForeignKey(
        Vehiculo, on_delete=models.PROTECT, related_name="ordenes"
    )
    categoria = models.ForeignKey(
        CategoriaServicio, on_delete=models.PROTECT, related_name="ordenes"
    )
    diagnostico = models.TextField(blank=True)
    costo_total = models.DecimalField(max_digits=10, decimal_places=2)
    estado = models.CharField(max_length=20, choices=ESTADOS, default="INGRESADA")
    fecha_creacion = models.DateTimeField(auto_now_add=True)
 
    def __str__(self):
        return self.folio

# El archivo define las 4 tablas principales del taller.
# Vehiculo.propietario usa CASCADE: al borrar un cliente, también se borran sus vehículos.
# OrdenTrabajo usa PROTECT para impedir borrar vehículos o categorías con órdenes asociadas.
# related_name permite consultar cliente.vehiculos y vehiculo.ordenes desde las relaciones.
# diagnostico puede estar vacío mientras la orden recién ingresada aún no tiene diagnóstico.
