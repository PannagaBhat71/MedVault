from django.urls import path
from . import views

urlpatterns = [
    path('', views.landing, name='landing'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('upload/', views.upload_document, name='upload_document'),
    path('documents/<int:pk>/toggle/', views.toggle_document_status, name='toggle_document_status'),
    path('documents/<int:pk>/download/', views.download_document, name='download_document'),
    path('chat/', views.chatbot_api, name='chatbot_api'),
]