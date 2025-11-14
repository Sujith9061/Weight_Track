from django.urls import path
from . import views

urlpatterns = [
    path('signup/', views.signup, name='signup'),
    path('login/', views.CustomLoginView.as_view(), name='login'),
    path('about/', views.about_us, name='about_us'),
    path('logout/', views.confirm_logout, name='logout'),
]
