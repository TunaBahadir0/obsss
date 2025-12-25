from django.urls import path
from . import views

urlpatterns = [
    
    path('', views.home, name='home'),
    
    
    path('select-verification/', views.select_verification, name='forgot_password'),
    
    
    path('forgot-password-email/', views.forgot_password_email, name='forgot_password_email'),
    path('forgot-password-phone/', views.forgot_password_phone, name='forgot_password_phone'),
    path('verify-email/', views.verify_email, name='verify_email'),
    path('verify-phone/', views.verify_phone, name='verify_phone'),
    path('reset-password/', views.reset_password, name='reset_password'),
    
    
    path('dashboard/', views.dashboard, name='dashboard'),
    path('logout/', views.logout_view, name='logout'),
]