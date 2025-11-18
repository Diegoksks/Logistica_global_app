from django.contrib import admin
from .models import Vehiculo, Aeronave, Conductor, Piloto, Ruta, Despacho, Cliente, Carga

# Registra el modelo Vehiculo en el admin
class VehiculoAdmin(admin.ModelAdmin):
    list_display = ('placa', 'tipo_transporte', 'marca', 'modelo', 'capacidad')
    search_fields = ('placa', 'marca', 'modelo')
    list_filter = ('tipo_transporte',)

admin.site.register(Vehiculo, VehiculoAdmin)

# Registra el modelo Aeronave en el admin
class AeronaveAdmin(admin.ModelAdmin):
    list_display = ('marca', 'modelo', 'tipo_aeronave', 'capacidad')
    search_fields = ('marca', 'modelo', 'tipo_aeronave')

admin.site.register(Aeronave, AeronaveAdmin)

# Registra el modelo Conductor en el admin
class ConductorAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'licencia', 'fecha_vencimiento_licencia')
    search_fields = ('nombre', 'licencia')
    list_filter = ('fecha_vencimiento_licencia',)

admin.site.register(Conductor, ConductorAdmin)

# Registra el modelo Piloto en el admin
class PilotoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'certificacion', 'fecha_vencimiento_certificacion')
    search_fields = ('nombre', 'certificacion')

admin.site.register(Piloto, PilotoAdmin)

# Registra el modelo Ruta en el admin
class RutaAdmin(admin.ModelAdmin):
    list_display = ('origen', 'destino', 'tipo_transporte')
    search_fields = ('origen', 'destino', 'tipo_transporte')
    list_filter = ('tipo_transporte',)

admin.site.register(Ruta, RutaAdmin)

# Registra el modelo Despacho en el admin
class DespachoAdmin(admin.ModelAdmin):
    list_display = ('vehiculo', 'aeronave', 'conductor', 'piloto', 'ruta', 'estado', 'fecha_despacho')
    search_fields = ('vehiculo__placa', 'conductor__nombre', 'ruta__origen', 'ruta__destino', 'estado')
    list_filter = ('estado', 'fecha_despacho')

admin.site.register(Despacho, DespachoAdmin)

# Registra el modelo Cliente en el admin
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'direccion', 'telefono')
    search_fields = ('nombre', 'direccion', 'telefono')

admin.site.register(Cliente, ClienteAdmin)

# Registra el modelo Carga en el admin
class CargaAdmin(admin.ModelAdmin):
    list_display = ('cliente', 'tipo', 'peso', 'valor')
    search_fields = ('cliente__nombre', 'tipo')
    list_filter = ('tipo',)

admin.site.register(Carga, CargaAdmin)
