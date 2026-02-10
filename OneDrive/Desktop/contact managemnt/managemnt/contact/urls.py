from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),  # Home page
    path('contacts/', views.contact_list, name='contact_list'),  # List all contacts
    path('contacts/add/', views.contact_add, name='contact_add'),  # Add new contact
    path('contacts/edit/<int:pk>/', views.contact_edit, name='contact_edit'),  # Edit contact
    path('contacts/delete/<int:pk>/', views.contact_delete, name='contact_delete'),  # Delete contact
]
