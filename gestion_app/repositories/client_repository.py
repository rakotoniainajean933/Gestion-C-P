"""
COUCHE REPOSITORY - ClientRepository
Responsabilité unique : communiquer avec la base de données.
Aucune logique métier ici — uniquement des opérations CRUD.

Flux : Controller → Service → Repository → Base de données
"""

from gestion_app.models import Client


class ClientRepository:
    """
    Repository pour les opérations CRUD sur les clients.
    Encapsule tout accès à la base de données pour les clients.
    """

    @staticmethod
    def get_all():
        """
        Récupère tous les clients, triés par date de création décroissante.
        Returns: QuerySet<Client>
        """
        return Client.objects.all()

    @staticmethod
    def get_by_id(client_id):
        """
        Récupère un client par son identifiant.
        Args:
            client_id (int): L'identifiant du client
        Returns: Client | None
        """
        try:
            return Client.objects.get(id=client_id)
        except Client.DoesNotExist:
            return None

    @staticmethod
    def get_by_email(email):
        """
        Récupère un client par son adresse email.
        Args:
            email (str): L'email recherché
        Returns: Client | None
        """
        try:
            return Client.objects.get(email=email)
        except Client.DoesNotExist:
            return None

    @staticmethod
    def create(nom, prenom, email, telephone=''):
        """
        Crée et sauvegarde un nouveau client en base.
        Args:
            nom (str): Nom de famille
            prenom (str): Prénom
            email (str): Adresse email unique
            telephone (str): Numéro de téléphone (optionnel)
        Returns: Client (instance créée)
        """
        client = Client(
            nom=nom,
            prenom=prenom,
            email=email,
            telephone=telephone
        )
        client.save()  # INSERT INTO clients ...
        return client

    @staticmethod
    def delete(client_id):
        """
        Supprime un client par son identifiant.
        Args:
            client_id (int): L'identifiant du client à supprimer
        Returns: bool (True si supprimé, False si introuvable)
        """
        client = ClientRepository.get_by_id(client_id)
        if client:
            client.delete()  # DELETE FROM clients WHERE id = ...
            return True
        return False

    @staticmethod
    def count():
        """
        Retourne le nombre total de clients.
        Returns: int
        """
        return Client.objects.count()

    @staticmethod
    def email_exists(email, exclude_id=None):
        """
        Vérifie si un email existe déjà en base.
        Args:
            email (str): Email à vérifier
            exclude_id (int): ID à exclure (utile pour la modification)
        Returns: bool
        """
        qs = Client.objects.filter(email=email)
        if exclude_id:
            qs = qs.exclude(id=exclude_id)
        return qs.exists()
