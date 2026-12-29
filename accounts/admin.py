from django.contrib import admin
from .models import PatientProfile
# Register your models here.

@admin.register(PatientProfile)

class PatientProfileAdmin(admin.ModelAdmin):
    list_display = ('full_name','user','age','blood_group','updated_at')
    search_fields = ('full_name','user_username')
    
