"""
COUCHE MODÈLE - Produit
Définit la structure de la table 'produits' en base de données.
"""

from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal


class Produit(models.Model):
    """
    Modèle représentant un produit dans la base de données.
    """

    nom = models.CharField(
        max_length=200,
        verbose_name="Nom du produit"
    )

    description = models.TextField(
        blank=True,
        verbose_name="Description",
        help_text="Description détaillée du produit (optionnel)"
    )

    prix = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.00'))],  # Prix >= 0
        verbose_name="Prix (€)"
    )

    quantite = models.PositiveIntegerField(
        default=0,
        verbose_name="Quantité en stock",
        help_text="Nombre d'unités disponibles"
    )

    date_creation = models.DateTimeField(
        auto_now_add=True,  # Rempli automatiquement à la création
        verbose_name="Date de création"
    )

    date_modification = models.DateTimeField(
        auto_now=True,  # Mis à jour à chaque modification
        verbose_name="Dernière modification"
    )

    class Meta:
        db_table = 'produits'
        ordering = ['-date_creation']
        verbose_name = 'Produit'
        verbose_name_plural = 'Produits'

    def __str__(self):
        return f"{self.nom} - {self.prix}€ (stock: {self.quantite})"

    @property
    def en_stock(self):
        """Retourne True si le produit est disponible."""
        return self.quantite > 0

    @property
    def valeur_stock(self):
        """Valeur totale du stock pour ce produit."""
        return self.prix * self.quantite
