"""
COUCHE REPOSITORY - ProduitRepository
Responsabilité unique : accès base de données pour les produits.
"""

from gestion_app.models import Produit


class ProduitRepository:
    """
    Repository pour les opérations CRUD sur les produits.
    """

    @staticmethod
    def get_all():
        """
        Récupère tous les produits triés par date de création.
        Returns: QuerySet<Produit>
        """
        return Produit.objects.all()

    @staticmethod
    def get_by_id(produit_id):
        """
        Récupère un produit par son identifiant.
        Returns: Produit | None
        """
        try:
            return Produit.objects.get(id=produit_id)
        except Produit.DoesNotExist:
            return None

    @staticmethod
    def create(nom, description, prix, quantite):
        """
        Crée et sauvegarde un nouveau produit.
        Args:
            nom (str): Nom du produit
            description (str): Description (peut être vide)
            prix (Decimal): Prix unitaire
            quantite (int): Quantité en stock
        Returns: Produit
        """
        produit = Produit(
            nom=nom,
            description=description,
            prix=prix,
            quantite=quantite
        )
        produit.save()  # INSERT INTO produits ...
        return produit

    @staticmethod
    def update(produit_id, nom, description, prix, quantite):
        """
        Met à jour un produit existant.
        Args:
            produit_id (int): ID du produit à modifier
            nom, description, prix, quantite: nouvelles valeurs
        Returns: Produit | None
        """
        produit = ProduitRepository.get_by_id(produit_id)
        if produit:
            produit.nom = nom
            produit.description = description
            produit.prix = prix
            produit.quantite = quantite
            produit.save()  # UPDATE produits SET ... WHERE id = ...
            return produit
        return None

    @staticmethod
    def delete(produit_id):
        """
        Supprime un produit par son identifiant.
        Returns: bool
        """
        produit = ProduitRepository.get_by_id(produit_id)
        if produit:
            produit.delete()
            return True
        return False

    @staticmethod
    def count():
        """Retourne le nombre total de produits."""
        return Produit.objects.count()

    @staticmethod
    def count_en_stock():
        """Retourne le nombre de produits avec stock > 0."""
        return Produit.objects.filter(quantite__gt=0).count()

    @staticmethod
    def valeur_totale_stock():
        """
        Calcule la valeur totale de tous les stocks.
        Returns: Decimal
        """
        from django.db.models import Sum, F, DecimalField, ExpressionWrapper
        result = Produit.objects.aggregate(
            total=Sum(
                ExpressionWrapper(F('prix') * F('quantite'), output_field=DecimalField())
            )
        )
        return result['total'] or 0
