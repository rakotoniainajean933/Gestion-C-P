"""
COUCHE CONTROLLER - DashboardController
Reçoit la requête HTTP GET sur '/', agrège les données du dashboard,
et retourne la page HTML du tableau de bord.

Flux : HTTP GET / → DashboardController → ClientService + ProduitService → template dashboard
"""

from django.shortcuts import render
from gestion_app.services import ClientService, ProduitService


def dashboard(request):
    """
    Vue principale : affiche le tableau de bord avec statistiques.
    """
    # Appel aux services pour collecter les métriques
    stats = {
        'nb_clients': ClientService.compter_clients(),
        'stats_produits': ProduitService.statistiques(),
        'derniers_clients': ClientService.lister_clients()[:5],   # 5 derniers
        'derniers_produits': ProduitService.lister_produits()[:5], # 5 derniers
    }

    return render(request, 'dashboard/index.html', stats)
