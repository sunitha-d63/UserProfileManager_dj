from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

from .views import home_view

urlpatterns = [
    path('', home_view, name='home'),  # Home page
    path('profile/', views.profile_view, name='profile'),
    path('register/', views.register_view, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='accounts/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
]

