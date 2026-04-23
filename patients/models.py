from django.db import models

# Le modèle Patient représente les informations d'un patient dans le système hospitalier.
class Patient(models.Model):
    """
    Définit les champs de données pour un patient, y compris son nom, âge,
    coordonnées et la date de création de son dossier.
    """
    first_name = models.CharField(max_length=100) # Prénom du patient
    last_name = models.CharField(max_length=100)  # Nom de famille du patient
    age = models.IntegerField()                    # Âge du patient
    email = models.EmailField()                   # Adresse e-mail de contact
    phone = models.CharField(max_length=20)       # Numéro de téléphone
    created_at = models.DateTimeField(auto_now_add=True) # Date et heure d'enregistrement automatique

    def __str__(self):
        """
        Retourne une représentation textuelle du patient (Prénom + Nom).
        Ceci est affiché dans l'interface d'administration de Django.
        """
        return self.first_name + " " + self.last_name
