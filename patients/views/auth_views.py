from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout

def user_login(request):
    """
    Gère la connexion des utilisateurs.
    - Si POST : Tente d'authentifier l'utilisateur avec le nom d'utilisateur et le mot de passe.
    - Si réussi : Connecte l'utilisateur et redirige vers le tableau de bord.
    """
    if request.method == "POST":
        # Authentification des informations d'identification
        user = authenticate(
            request, 
            username=request.POST.get('username'), 
            password=request.POST.get('password')
        )
        if user:
            login(request, user) # Ouvre une session pour l'utilisateur
            return redirect('dashboard')
            
    return render(request, 'login.html')

def user_logout(request):
    """
    Déconnecte l'utilisateur actuel et le redirige vers la page de connexion.
    """
    logout(request) # Ferme la session de l'utilisateur
    return redirect('login')