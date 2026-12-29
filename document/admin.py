from django.contrib import admin
from .models import MedicalDocument
# Register your models here.

@admin.register(MedicalDocument)
class MedicalDocumentAdmin(admin.ModelAdmin):

    list_display = ('title','owner','category','document_date','is_current','uploaded_at')
    list_filter = ('category','is_current')
    search_fields = ('title','owner_username')
    
