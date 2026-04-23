from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from ..models import Patient

@login_required
def patient_list(request):
    """
    Affiche la liste complète des patients enregistrés.
    Nécessite que l'utilisateur soit connecté (@login_required).
    """
    patients = Patient.objects.all()
    return render(request, 'patients/list.html', {'patients': patients})

@login_required
def patient_create(request):
    """
    Gère la création d'un nouveau patient.
    - Si la méthode est POST : Enregistre les données envoyées par le formulaire.
    - Sinon : Affiche le formulaire de création vide.
    """
    if request.method == "POST":
        # Création d'un objet Patient avec les données du formulaire
        Patient.objects.create(
            first_name=request.POST['first_name'],
            last_name=request.POST['last_name'],
            age=request.POST['age'],
            email=request.POST['email'],
            phone=request.POST['phone']
        )
        # Redirection vers la liste des patients après l'ajout
        return redirect('patient_list')
    return render(request, 'patients/create.html')

@login_required
def patient_update(request, id):
    """
    Gère la modification des informations d'un patient existant.
    - id : L'identifiant unique du patient à modifier.
    """
    # Récupère le patient par son ID ou renvoie une erreur 404 s'il n'existe pas
    patient = get_object_or_404(Patient, id=id)
    
    if request.method == "POST":
        # Mise à jour des champs avec les nouvelles données
        patient.first_name = request.POST['first_name']
        patient.last_name = request.POST['last_name']
        patient.age = request.POST['age']
        patient.email = request.POST['email']
        patient.phone = request.POST['phone']
        patient.save() # Enregistrement des modifications en base de données
        return redirect('patient_list')
        
    return render(request, 'patients/update.html', {'patient': patient})

@login_required
def patient_delete(request, id):
    """
    Supprime un patient de la base de données.
    """
    patient = get_object_or_404(Patient, id=id)
    patient.delete() # Suppression physique de l'enregistrement
    return redirect('patient_list')