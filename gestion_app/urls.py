"""
Routage URL de l'application gestion_app.
Chaque URL est associée à une vue (controller) et porte un nom
pour faciliter les redirections et les liens dans les templates.

Structure des URLs :
  /                          → Dashboard
  /clients/                  → Liste des clients
  /clients/ajouter/          → Formulaire d'ajout client
  /clients/<id>/supprimer/   → Suppression d'un client
  /produits/                 → Liste des produits
  /produits/ajouter/         → Formulaire d'ajout produit
  /produits/<id>/modifier/   → Formulaire de modification
  /produits/<id>/supprimer/  → Suppression d'un produit
"""

from django.urls import path, include

# ─── URLs Clients ───────────────────────────────────────────────────────────
from gestion_app.controllers.client_controller import (
    liste_clients,
    ajouter_client,
    supprimer_client,
)

# ─── URLs Produits ──────────────────────────────────────────────────────────
from gestion_app.controllers.produit_controller import (
    liste_produits,
    ajouter_produit,
    modifier_produit,
    supprimer_produit,
)

# ─── Dashboard ──────────────────────────────────────────────────────────────
from gestion_app.controllers.dashboard_controller import dashboard

# Namespace pour les URLs clients (permet d'écrire {% url 'clients:liste' %})
clients_urlpatterns = [
    path('', liste_clients, name='liste'),
    path('ajouter/', ajouter_client, name='ajouter'),
    path('<int:client_id>/supprimer/', supprimer_client, name='supprimer'),
]

# Namespace pour les URLs produits
produits_urlpatterns = [
    path('', liste_produits, name='liste'),
    path('ajouter/', ajouter_produit, name='ajouter'),
    path('<int:produit_id>/modifier/', modifier_produit, name='modifier'),
    path('<int:produit_id>/supprimer/', supprimer_produit, name='supprimer'),
]

# URLs racine de l'application
urlpatterns = [
    path('', dashboard, name='dashboard'),
    path('clients/', include((clients_urlpatterns, 'clients'))),
    path('produits/', include((produits_urlpatterns, 'produits'))),
]
