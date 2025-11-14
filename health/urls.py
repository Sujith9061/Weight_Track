from django.contrib import admin
from django.urls import path, include
from django.contrib.auth.views import LogoutView

from greeting import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('greeting.urls')),
    path('', include('tracking.urls')),
    path('logout/', LogoutView.as_view(next_page='login'), name='logout'),
    path('logout/', views.confirm_logout, name='logout'),
    
]
