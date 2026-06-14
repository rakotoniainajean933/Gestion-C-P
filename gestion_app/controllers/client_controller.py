"""
COUCHE CONTROLLER - ClientController
Responsabilité : recevoir les requêtes HTTP, appeler le service,
retourner une réponse HTTP (page HTML ou redirection).

NE CONTIENT PAS de logique métier — il délègue tout au Service.

Flux complet :
  Browser → URL → Controller → Service → Repository → SQLite
                                                     ↓
  Browser ← HTML Template ← Controller ← Service ←←←↓
"""

from django.shortcuts import render, redirect
from django.contrib import messages  # Messages flash Django

from gestion_app.services import ClientService, ClientValidationError


def liste_clients(request):
    """
    GET /clients/ — Affiche la liste de tous les clients.
    
    1. Appelle ClientService pour récupérer les clients
    2. Passe les données au template HTML
    3. Retourne la page rendue
    """
    clients = ClientService.lister_clients()
    context = {
        'clients': clients,
        'nb_clients': clients.count(),
        'page_title': 'Gestion des Clients',
    }
    return render(request, 'clients/liste.html', context)


def ajouter_client(request):
    """
    GET  /clients/ajouter/ — Affiche le formulaire d'ajout
    POST /clients/ajouter/ — Traite la soumission du formulaire
    
    La protection CSRF est gérée automatiquement par Django
    (middleware CsrfViewMiddleware + tag {% csrf_token %} dans le template).
    """
    if request.method == 'POST':
        # Récupération des données du formulaire HTML
        nom = request.POST.get('nom', '')
        prenom = request.POST.get('prenom', '')
        email = request.POST.get('email', '')
        telephone = request.POST.get('telephone', '')

        try:
            # Délégation au service — validation + création
            client = ClientService.ajouter_client(nom, prenom, email, telephone)

            # Message flash de succès (affiché sur la page suivante)
            messages.success(
                request,
                f"✅ Client '{client.nom_complet}' ajouté avec succès !"
            )
            return redirect('clients:liste')  # Redirection après POST (pattern PRG)

        except ClientValidationError as e:
            # Erreur de validation métier : on réaffiche le formulaire avec l'erreur
            messages.error(request, f"❌ Erreur : {str(e)}")
            # On remet les données dans le formulaire pour éviter de tout ressaisir
            context = {
                'page_title': 'Ajouter un Client',
                'form_data': {
                    'nom': nom, 'prenom': prenom,
                    'email': email, 'telephone': telephone
                }
            }
            return render(request, 'clients/ajouter.html', context)

    # GET : affichage du formulaire vide
    return render(request, 'clients/ajouter.html', {'page_title': 'Ajouter un Client'})


def supprimer_client(request, client_id):
    """
    POST /clients/<id>/supprimer/ — Supprime un client.
    
    On utilise POST (pas GET) pour les suppressions — bonne pratique REST.
    Protection CSRF active via le formulaire template.
    """
    if request.method == 'POST':
        try:
            # Récupération du nom avant suppression (pour le message)
            client = ClientService.get_client(client_id)
            nom_complet = client.nom_complet

            ClientService.supprimer_client(client_id)
            messages.success(request, f"🗑️ Client '{nom_complet}' supprimé avec succès.")

        except ClientValidationError as e:
            messages.error(request, f"❌ Erreur : {str(e)}")

    return redirect('clients:liste')
