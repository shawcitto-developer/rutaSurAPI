import re
 
from rest_framework import serializers
 
from .models import Cliente, CategoriaServicio, Vehiculo, OrdenTrabajo
 
 
# Convierte clientes a JSON y valida el RUT antes de guardar.
class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = ["id", "rut", "nombre", "correo", "telefono"]
 
    def validate_rut(self, value):
        if " " in value:
            raise serializers.ValidationError("El RUT no puede contener espacios.")
        value = value.replace(".", "").upper()
        if not re.fullmatch(r"\d{7,8}-[\dK]", value):
            raise serializers.ValidationError(
                "Formato de RUT inválido. Use el formato 12345678-5 (con guion y dígito verificador)."
            )
        existe = Cliente.objects.filter(rut=value)
        if self.instance:
            existe = existe.exclude(pk=self.instance.pk)
        if existe.exists():
            raise serializers.ValidationError("Ya existe un cliente con este RUT.")
        return value
 
 
# Convierte categorías de servicio a JSON y valida sus datos automáticamente.
class CategoriaServicioSerializer(serializers.ModelSerializer):
    class Meta:
        model = CategoriaServicio
        fields = ["id", "nombre", "descripcion", "activa"]
 
 
# Convierte vehículos a JSON y valida año, patente y datos relacionados.
class VehiculoSerializer(serializers.ModelSerializer):
    propietario_nombre = serializers.CharField(
        source="propietario.nombre", read_only=True
    )
 
    class Meta:
        model = Vehiculo
        fields = [
            "id", "patente", "marca", "modelo", "anio",
            "propietario", "propietario_nombre",
        ]
 
    def validate_anio(self, value):
        if value < 1960 or value > 2027:
            raise serializers.ValidationError(
                "El año debe estar entre 1960 y 2027."
            )
        return value
 
    def validate_patente(self, value):
        value = value.strip().upper()
        if len(value) < 6 or not value.isalnum():
            raise serializers.ValidationError(
                "La patente debe tener al menos 6 caracteres alfanuméricos."
            )
        existe = Vehiculo.objects.filter(patente=value)
        if self.instance:
            existe = existe.exclude(pk=self.instance.pk)
        if existe.exists():
            raise serializers.ValidationError("Ya existe un vehículo con esta patente.")
        return value
 
 
# Convierte órdenes a JSON y aplica las reglas de costo y finalización.
class OrdenTrabajoSerializer(serializers.ModelSerializer):
    vehiculo_patente = serializers.CharField(source="vehiculo.patente", read_only=True)
    categoria_nombre = serializers.CharField(source="categoria.nombre", read_only=True)
 
    class Meta:
        model = OrdenTrabajo
        fields = [
            "id", "folio", "vehiculo", "vehiculo_patente",
            "categoria", "categoria_nombre", "diagnostico",
            "costo_total", "estado", "fecha_creacion",
        ]
        read_only_fields = ["fecha_creacion"]
 
    def validate_costo_total(self, value):
        if value <= 0:
            raise serializers.ValidationError("El costo total debe ser mayor a 0.")
        return value
 
    def validate(self, attrs):
        # En un PATCH pueden venir solo algunos campos: usamos el valor actual si falta
        actual = self.instance
        categoria = attrs.get("categoria", getattr(actual, "categoria", None))
        estado = attrs.get("estado", getattr(actual, "estado", "INGRESADA"))
        diagnostico = attrs.get("diagnostico", getattr(actual, "diagnostico", ""))
 
        if categoria is not None and not categoria.activa:
            raise serializers.ValidationError(
                {"categoria": "No se puede usar una categoría de servicio inactiva."}
            )
        if estado == "FINALIZADA" and len(diagnostico.strip()) < 15:
            raise serializers.ValidationError(
                {"diagnostico": "Para finalizar una orden el diagnóstico debe tener al menos 15 caracteres."}
            )
        return attrs

