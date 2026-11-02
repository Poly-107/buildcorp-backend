from django.db import models

class Herramienta(models.Model):
    ESTADOS = [
        ('DISPONIBLE', 'Disponible'),
        ('EN_USO', 'En Uso'),
        ('MANTENIMIENTO', 'En Mantenimiento'),
        ('BAJA', 'Decommissioned / Baja'),
    ]
    
    nombre = models.CharField(max_length=150)
    codigo = models.CharField(max_length=50, unique=True)
    categoria = models.CharField(max_length=100)
    estado = models.CharField(max_length=20, choices=ESTADOS, default='DISPONIBLE')
    precio_alquiler_dia = models.DecimalField(max_digits=10, decimal_places=2)
    descripcion = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.codigo} - {self.nombre} ({self.estado})"


class Contratista(models.Model):
    nombre_empresa = models.CharField(max_length=150)
    rut = models.CharField(max_length=20, unique=True)
    contacto = models.CharField(max_length=100)
    correo = models.EmailField()
    telefono = models.CharField(max_length=20)
    es_moroso = models.BooleanField(default=False)  # Sistema de alerta de morosidad

    def __str__(self):
        status = " [MOROSO]" if self.es_moroso else ""
        return f"{self.nombre_empresa} ({self.rut}){status}"


class Prestamo(models.Model):
    herramienta = models.ForeignKey(Herramienta, on_delete=models.CASCADE)
    contratista = models.ForeignKey(Contratista, on_delete=models.CASCADE)
    fecha_prestamo = models.DateTimeField(auto_now_add=True)
    fecha_devolucion_estimada = models.DateField()
    fecha_devolucion_real = models.DateTimeField(blank=True, null=True)
    devuelto = models.BooleanField(default=False)
    
    # Campo para firma digital (texto cifrado o ruta de imagen de firma)
    firma_digital = models.TextField(blank=True, null=True, help_text="Datos de la firma digital de entrega")
    observaciones = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Préstamo: {self.herramienta.nombre} -> {self.contratista.nombre_empresa}"


class Mantenimiento(models.Model):
    herramienta = models.ForeignKey(Herramienta, on_delete=models.CASCADE)
    fecha_programada = models.DateField()
    descripcion = models.TextField()
    realizado = models.BooleanField(default=False)
    costo = models.DecimalField(max_digits=10, decimal_places=2, default=0.0)

    def __str__(self):
        return f"Mantención de {self.herramienta.nombre} ({self.fecha_programada})"