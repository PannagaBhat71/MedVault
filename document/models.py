from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class MedicalDocument(models.Model):
    class Category(models.TextChoices):
        PRESCRIPTION = 'PRESCRIPTION', 'Prescription'
        LAB_REPORT = 'LAB_REPORT', 'Lab Report'
        DISCHARGE_NOTE = 'DISCHARGE_NOTE', 'Discharge Note'
        SCAN = 'SCAN', 'Scan'
        OTHER = 'OTHER', 'Other'

    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='documents')
    title = models.CharField(max_length=200)
    category = models.CharField(max_length=20, choices=Category.choices)
    file = models.FileField(upload_to='medical_docs/%Y/%m/')
    document_date = models.DateField()
    is_current = models.BooleanField(default=True)
    notes = models.TextField(blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-document_date', '-uploaded_at']

    def __str__(self):
        return f"{self.title} ({self.get_category_display()})"