from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('login/', views.login_view, name='login'),
    path('inscription/', views.inscription_view, name='inscription'),
    path('forgot-password/', views.forgot_password_view, name='forgot_password'),
    path('reset-password/', views.reset_password_view, name='reset_password'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('logout/', views.logout_view, name='logout'),
    path('ajouter-animal/', views.ajouter_animal_view, name='ajouter_animal'),
    path('modifier-animal/', views.modifier_animal_view, name='modifier_animal'),

]