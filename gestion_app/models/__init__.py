"""
Package modèles — exporte tous les modèles pour accès simplifié.
Usage : from gestion_app.models import Client, Produit
"""
from .client import Client
from .produit import Produit

__all__ = ['Client', 'Produit']
