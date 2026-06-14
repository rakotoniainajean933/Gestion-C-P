"""
COUCHE SERVICE - ProduitService
Responsabilité : logique métier et validation pour les produits.
"""

from decimal import Decimal, InvalidOperation
from gestion_app.repositories import ProduitRepository


class ProduitValidationError(Exception):
    """Exception déclenchée lors d'une erreur de validation produit."""
    pass


class ProduitService:
    """
    Service gérant la logique métier des produits.
    """

    @staticmethod
    def lister_produits():
        """Récupère tous les produits."""
        return ProduitRepository.get_all()

    @staticmethod
    def _valider_donnees_produit(nom, description, prix_str, quantite_str):
        """
        Méthode privée : valide et convertit les données d'un produit.
        
        Returns: tuple (nom, description, prix, quantite) nettoyés et convertis
        Raises: ProduitValidationError si invalide
        """
        # Nettoyage
        nom = nom.strip() if nom else ''
        description = description.strip() if description else ''

        # Champs obligatoires
        if not nom:
            raise ProduitValidationError("Le nom du produit est obligatoire.")
        if len(nom) > 200:
            raise ProduitValidationError("Le nom ne peut pas dépasser 200 caractères.")

        # Validation et conversion du prix
        try:
            prix = Decimal(str(prix_str).replace(',', '.'))
            if prix < 0:
                raise ProduitValidationError("Le prix ne peut pas être négatif.")
            if prix > Decimal('999999.99'):
                raise ProduitValidationError("Le prix dépasse la valeur maximale autorisée.")
            # Arrondi à 2 décimales
            prix = prix.quantize(Decimal('0.01'))
        except (InvalidOperation, ValueError):
            raise ProduitValidationError("Le prix doit être un nombre valide (ex: 19.99).")

        # Validation et conversion de la quantité
        try:
            quantite = int(quantite_str)
            if quantite < 0:
                raise ProduitValidationError("La quantité ne peut pas être négative.")
            if quantite > 1000000:
                raise ProduitValidationError("La quantité dépasse le maximum autorisé (1 000 000).")
        except (ValueError, TypeError):
            raise ProduitValidationError("La quantité doit être un nombre entier.")

        return nom, description, prix, quantite

    @staticmethod
    def ajouter_produit(nom, description, prix_str, quantite_str):
        """
        Valide et crée un nouveau produit.
        
        Args:
            nom (str): Nom du produit
            description (str): Description (optionnelle)
            prix_str (str/float): Prix (sera converti en Decimal)
            quantite_str (str/int): Quantité (sera convertie en int)
        
        Returns: Produit
        Raises: ProduitValidationError
        """
        nom, description, prix, quantite = ProduitService._valider_donnees_produit(
            nom, description, prix_str, quantite_str
        )
        return ProduitRepository.create(nom, description, prix, quantite)

    @staticmethod
    def modifier_produit(produit_id, nom, description, prix_str, quantite_str):
        """
        Valide et met à jour un produit existant.
        
        Returns: Produit mis à jour
        Raises: ProduitValidationError
        """
        # Vérification de l'existence
        produit = ProduitRepository.get_by_id(produit_id)
        if not produit:
            raise ProduitValidationError(f"Produit #{produit_id} introuvable.")

        # Validation des nouvelles données
        nom, description, prix, quantite = ProduitService._valider_donnees_produit(
            nom, description, prix_str, quantite_str
        )

        return ProduitRepository.update(produit_id, nom, description, prix, quantite)

    @staticmethod
    def supprimer_produit(produit_id):
        """
        Supprime un produit après vérification.
        
        Returns: bool
        Raises: ProduitValidationError
        """
        produit = ProduitRepository.get_by_id(produit_id)
        if not produit:
            raise ProduitValidationError(f"Produit #{produit_id} introuvable.")
        return ProduitRepository.delete(produit_id)

    @staticmethod
    def get_produit(produit_id):
        """Récupère un produit par ID."""
        produit = ProduitRepository.get_by_id(produit_id)
        if not produit:
            raise ProduitValidationError(f"Produit #{produit_id} introuvable.")
        return produit

    @staticmethod
    def statistiques():
        """
        Calcule les statistiques des produits pour le dashboard.
        Returns: dict
        """
        return {
            'total': ProduitRepository.count(),
            'en_stock': ProduitRepository.count_en_stock(),
            'valeur_stock': ProduitRepository.valeur_totale_stock(),
        }
