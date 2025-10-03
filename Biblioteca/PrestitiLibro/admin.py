from django.contrib import admin
from .models import Catalogo
from .models import Prestiti

admin.site.register(Catalogo)
admin.site.register(Prestiti)

# Register your models here.
