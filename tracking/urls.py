from django.urls import path
from . import views

urlpatterns = [
    path('', views.list_weights, name='list_weights'),
    path('add/', views.add_weight, name='add_weight'),
    path('edit/<int:pk>/', views.edit_weight, name='edit_weight'),
    path('delete/<int:pk>/', views.delete_weight, name='delete_weight'),
    path('weight-loss/', views.weight_loss, name='weight_loss'),
    
]
