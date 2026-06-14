"""
COUCHE MODÈLE - Client
Définit la structure de la table 'clients' en base de données.
Django ORM traduit cette classe en SQL automatiquement.
"""

from django.db import models


class Client(models.Model):
    """
    Modèle représentant un client dans la base de données.
    Chaque attribut correspond à une colonne en base SQLite.
    """

    # Identifiant unique auto-généré (BigAutoField par défaut)
    # id est créé automatiquement par Django

    nom = models.CharField(
        max_length=100,
        verbose_name="Nom",
        help_text="Nom de famille du client"
    )

    prenom = models.CharField(
        max_length=100,
        verbose_name="Prénom",
        help_text="Prénom du client"
    )

    email = models.EmailField(
        unique=True,  # Email unique par client
        verbose_name="Email",
        help_text="Adresse email (doit être unique)"
    )

    telephone = models.CharField(
        max_length=20,
        blank=True,  # Champ optionnel
        verbose_name="Téléphone",
        help_text="Numéro de téléphone (optionnel)"
    )

    date_creation = models.DateTimeField(
        auto_now_add=True,  # Rempli automatiquement à la création
        verbose_name="Date de création"
    )

    class Meta:
        db_table = 'clients'          # Nom de la table en base
        ordering = ['-date_creation']  # Tri par défaut : plus récent en premier
        verbose_name = 'Client'
        verbose_name_plural = 'Clients'

    def __str__(self):
        """Représentation lisible du client."""
        return f"{self.prenom} {self.nom} ({self.email})"

    @property
    def nom_complet(self):
        """Propriété calculée : prénom + nom."""
        return f"{self.prenom} {self.nom}"
