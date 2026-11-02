from django.contrib import admin
from .models import Herramienta, Contratista, Prestamo, Mantenimiento

admin.site.register(Herramienta)
admin.site.register(Contratista)
admin.site.register(Prestamo)
admin.site.register(Mantenimiento)