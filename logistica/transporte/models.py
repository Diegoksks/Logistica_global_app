from django.db import models

# Modelo Vehiculo
class Vehiculo(models.Model):
    # Definimos los posibles valores para el tipo de transporte
    TIPOS_TRANSPORTE = [
        ('TERRESTRE', 'Terrestre'),
        ('AEREO', 'Aéreo'),
    ]
    
    tipo_transporte = models.CharField(max_length=10, choices=TIPOS_TRANSPORTE)
    marca = models.CharField(max_length=100)
    modelo = models.CharField(max_length=100)
    placa = models.CharField(max_length=10, unique=True)
    capacidad = models.IntegerField()

    def __str__(self):
        return self.placa

# Modelo Aeronave
class Aeronave(models.Model):
    tipo_aeronave = models.CharField(max_length=100)
    marca = models.CharField(max_length=100)
    modelo = models.CharField(max_length=100)
    capacidad = models.IntegerField()

    def __str__(self):
        return f"{self.marca} {self.modelo}"

# Modelo Conductor
class Conductor(models.Model):
    nombre = models.CharField(max_length=100)
    licencia = models.CharField(max_length=20, unique=True)
    fecha_vencimiento_licencia = models.DateField()

    def __str__(self):
        return self.nombre

# Modelo Piloto
class Piloto(models.Model):
    nombre = models.CharField(max_length=100)
    certificacion = models.CharField(max_length=100)
    fecha_vencimiento_certificacion = models.DateField()

    def __str__(self):
        return self.nombre

# Modelo Ruta
class Ruta(models.Model):
    origen = models.CharField(max_length=100)
    destino = models.CharField(max_length=100)
    tipo_transporte = models.CharField(max_length=10, choices=[('TERRESTRE', 'Terrestre'), ('AEREO', 'Aéreo')])

    def __str__(self):
        return f"{self.origen} - {self.destino}"

# Modelo Despacho
class Despacho(models.Model):
    # Definimos los posibles valores para el estado del despacho
    ESTADOS_DESPACHO = [
        ('EN_RUTA', 'En Ruta'),
        ('ENTREGADO', 'Entregado'),
        ('PENDIENTE', 'Pendiente'),
    ]
    
    # Relaciones de clave foránea
    vehiculo = models.ForeignKey(Vehiculo, on_delete=models.CASCADE, null=True, blank=True)
    aeronave = models.ForeignKey(Aeronave, on_delete=models.CASCADE, null=True, blank=True)
    conductor = models.ForeignKey(Conductor, on_delete=models.CASCADE, null=True, blank=True)
    piloto = models.ForeignKey(Piloto, on_delete=models.CASCADE, null=True, blank=True)
    ruta = models.ForeignKey('Ruta', on_delete=models.CASCADE)  # 'Ruta' como cadena para evitar import circular
    fecha_despacho = models.DateTimeField(auto_now_add=True)
    estado = models.CharField(max_length=10, choices=ESTADOS_DESPACHO, default='PENDIENTE')

    def __str__(self):
        return f"Despacho {self.id} - {self.ruta}"

# Modelo Cliente
class Cliente(models.Model):
    nombre = models.CharField(max_length=100)
    direccion = models.CharField(max_length=200)
    telefono = models.CharField(max_length=20)

    def __str__(self):
        return self.nombre

# Modelo Carga
class Carga(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    peso = models.DecimalField(max_digits=10, decimal_places=2)
    tipo = models.CharField(max_length=100)
    valor = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"Carga {self.id} - {self.tipo}"
