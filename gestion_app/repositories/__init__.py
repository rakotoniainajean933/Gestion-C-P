"""
Package repositories — couche d'accès aux données.
"""
from .client_repository import ClientRepository
from .produit_repository import ProduitRepository

__all__ = ['ClientRepository', 'ProduitRepository']
