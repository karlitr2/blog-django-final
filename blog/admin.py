from django.contrib import admin
from .models import Post

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display=('id','titulo','creado','actualizado')
    search_fields=('titulo','contenido')
    list_filter=('creado',)
