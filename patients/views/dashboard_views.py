from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from ..models import Patient

@login_required
def dashboard(request):
    """
    Vue principale du tableau de bord.
    Calcule le nombre total de patients pour l'afficher sur la page d'accueil.
    """
    total_patients = Patient.objects.count() # Compte le nombre d'enregistrements dans la table Patient
    return render(request, 'dashboard.html', {'total_patients': total_patients})