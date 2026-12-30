from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('upload/', views.upload_document, name='upload_document'),
    path('documents/<int:pk>/toggle/', views.toggle_document_status, name='toggle_document_status'),
]