"""
COUCHE CONTROLLER - ProduitController
Gère les requêtes HTTP pour la gestion des produits.
Délègue toute la logique métier à ProduitService.
"""

from django.shortcuts import render, redirect
from django.contrib import messages

from gestion_app.services import ProduitService, ProduitValidationError


def liste_produits(request):
    """
    GET /produits/ — Affiche la liste de tous les produits.
    """
    produits = ProduitService.lister_produits()
    stats = ProduitService.statistiques()

    context = {
        'produits': produits,
        'stats': stats,
        'page_title': 'Gestion des Produits',
    }
    return render(request, 'produits/liste.html', context)


def ajouter_produit(request):
    """
    GET  /produits/ajouter/ — Affiche le formulaire
    POST /produits/ajouter/ — Traite la création
    """
    if request.method == 'POST':
        nom = request.POST.get('nom', '')
        description = request.POST.get('description', '')
        prix = request.POST.get('prix', '')
        quantite = request.POST.get('quantite', '0')

        try:
            produit = ProduitService.ajouter_produit(nom, description, prix, quantite)
            messages.success(request, f"✅ Produit '{produit.nom}' ajouté avec succès !")
            return redirect('produits:liste')

        except ProduitValidationError as e:
            messages.error(request, f"❌ Erreur : {str(e)}")
            context = {
                'page_title': 'Ajouter un Produit',
                'form_data': {
                    'nom': nom, 'description': description,
                    'prix': prix, 'quantite': quantite
                }
            }
            return render(request, 'produits/ajouter.html', context)

    return render(request, 'produits/ajouter.html', {'page_title': 'Ajouter un Produit'})


def modifier_produit(request, produit_id):
    """
    GET  /produits/<id>/modifier/ — Affiche le formulaire pré-rempli
    POST /produits/<id>/modifier/ — Traite la modification
    """
    try:
        produit = ProduitService.get_produit(produit_id)
    except ProduitValidationError as e:
        messages.error(request, f"❌ {str(e)}")
        return redirect('produits:liste')

    if request.method == 'POST':
        nom = request.POST.get('nom', '')
        description = request.POST.get('description', '')
        prix = request.POST.get('prix', '')
        quantite = request.POST.get('quantite', '0')

        try:
            produit_maj = ProduitService.modifier_produit(
                produit_id, nom, description, prix, quantite
            )
            messages.success(request, f"✅ Produit '{produit_maj.nom}' modifié avec succès !")
            return redirect('produits:liste')

        except ProduitValidationError as e:
            messages.error(request, f"❌ Erreur : {str(e)}")
            context = {
                'page_title': 'Modifier un Produit',
                'produit': produit,
                'form_data': {
                    'nom': nom, 'description': description,
                    'prix': prix, 'quantite': quantite
                }
            }
            return render(request, 'produits/modifier.html', context)

    # GET : pré-remplissage du formulaire avec les données actuelles
    context = {
        'page_title': f'Modifier : {produit.nom}',
        'produit': produit,
    }
    return render(request, 'produits/modifier.html', context)


def supprimer_produit(request, produit_id):
    """
    POST /produits/<id>/supprimer/ — Supprime un produit.
    """
    if request.method == 'POST':
        try:
            produit = ProduitService.get_produit(produit_id)
            nom = produit.nom
            ProduitService.supprimer_produit(produit_id)
            messages.success(request, f"🗑️ Produit '{nom}' supprimé avec succès.")
        except ProduitValidationError as e:
            messages.error(request, f"❌ Erreur : {str(e)}")

    return redirect('produits:liste')
