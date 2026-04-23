from django.urls import path
from . import views

# urlpatterns définit la correspondance entre les URLs (adresses web) et les fonctions de vue (logique).
urlpatterns = [
    # Page d'accueil du tableau de bord
    path('', views.dashboard, name='dashboard'),
    
    # Authentification : Connexion et Déconnexion
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
   
    # Gestion des patients (CRUD)
    path('patients/', views.patient_list, name='patient_list'),           # Liste de tous les patients
    path('patients/add/', views.patient_create, name='patient_create'),   # Formulaire d'ajout d'un patient
    path('patients/<int:id>/edit/', views.patient_update, name='patient_update'), # Formulaire de modification
    path('patients/<int:id>/delete/', views.patient_delete, name='patient_delete'), # Suppression d'un patient
]