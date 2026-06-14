"""
COUCHE SERVICE - ClientService
Responsabilité : logique métier, validation des données, règles business.
Le service ne sait pas d'où viennent les données (HTTP, formulaire, API).
Il s'appuie sur le Repository pour la persistence.

Flux : Controller → Service → Repository → DB
"""

from gestion_app.repositories import ClientRepository


class ClientValidationError(Exception):
    """Exception déclenchée lors d'une erreur de validation métier."""
    pass


class ClientService:
    """
    Service gérant la logique métier des clients.
    Valide les données avant tout accès base de données.
    """

    @staticmethod
    def lister_clients():
        """
        Récupère la liste de tous les clients.
        Returns: QuerySet<Client>
        """
        return ClientRepository.get_all()

    @staticmethod
    def ajouter_client(nom, prenom, email, telephone=''):
        """
        Valide les données et crée un nouveau client.
        
        Args:
            nom (str): Nom de famille
            prenom (str): Prénom
            email (str): Email unique
            telephone (str): Téléphone (optionnel)
        
        Returns: Client (instance créée)
        
        Raises:
            ClientValidationError: Si les données sont invalides
        """
        # === VALIDATION DES DONNÉES ===

        # Nettoyage des espaces
        nom = nom.strip() if nom else ''
        prenom = prenom.strip() if prenom else ''
        email = email.strip().lower() if email else ''
        telephone = telephone.strip() if telephone else ''

        # Champs obligatoires
        if not nom:
            raise ClientValidationError("Le nom est obligatoire.")
        if not prenom:
            raise ClientValidationError("Le prénom est obligatoire.")
        if not email:
            raise ClientValidationError("L'email est obligatoire.")

        # Longueurs maximales
        if len(nom) > 100:
            raise ClientValidationError("Le nom ne peut pas dépasser 100 caractères.")
        if len(prenom) > 100:
            raise ClientValidationError("Le prénom ne peut pas dépasser 100 caractères.")

        # Format email basique
        if '@' not in email or '.' not in email.split('@')[-1]:
            raise ClientValidationError("Format d'email invalide.")

        # Unicité de l'email
        if ClientRepository.email_exists(email):
            raise ClientValidationError(f"Un client avec l'email '{email}' existe déjà.")

        # Validation téléphone (si fourni)
        if telephone:
            # Supprime espaces, tirets, parenthèses pour la validation
            tel_clean = telephone.replace(' ', '').replace('-', '').replace('(', '').replace(')', '').replace('+', '')
            if not tel_clean.isdigit():
                raise ClientValidationError("Le téléphone ne doit contenir que des chiffres, espaces, tirets ou parenthèses.")
            if len(tel_clean) < 7 or len(tel_clean) > 15:
                raise ClientValidationError("Le numéro de téléphone doit contenir entre 7 et 15 chiffres.")

        # === CRÉATION EN BASE ===
        return ClientRepository.create(nom, prenom, email, telephone)

    @staticmethod
    def supprimer_client(client_id):
        """
        Supprime un client après vérification de son existence.
        
        Args:
            client_id (int): L'identifiant du client
        
        Returns: bool
        
        Raises:
            ClientValidationError: Si le client n'existe pas
        """
        if not client_id:
            raise ClientValidationError("Identifiant client invalide.")

        client = ClientRepository.get_by_id(client_id)
        if not client:
            raise ClientValidationError(f"Aucun client trouvé avec l'identifiant {client_id}.")

        return ClientRepository.delete(client_id)

    @staticmethod
    def compter_clients():
        """Retourne le nombre total de clients."""
        return ClientRepository.count()

    @staticmethod
    def get_client(client_id):
        """
        Récupère un client par son ID.
        Raises: ClientValidationError si introuvable
        """
        client = ClientRepository.get_by_id(client_id)
        if not client:
            raise ClientValidationError(f"Client #{client_id} introuvable.")
        return client
