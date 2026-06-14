# 🏢 GestionApp — Application Django de Gestion Clients & Produits

Application web professionnelle Django avec architecture en couches (Controller / Service / Repository),
interface Bootstrap 5 moderne, et base de données SQLite.

---

## 📁 Structure du projet

```
project/
│
├── manage.py                          # Point d'entrée Django
├── requirements.txt                   # Dépendances Python
├── db.sqlite3                         # Base de données SQLite (créée après migrate)
│
├── config/                            # Configuration globale Django
│   ├── __init__.py
│   ├── settings.py                    # Paramètres : DB, apps, middleware, templates
│   ├── urls.py                        # URLs racine du projet
│   └── wsgi.py                        # Déploiement WSGI
│
└── gestion_app/                       # Application principale
    │
    ├── __init__.py
    ├── apps.py                        # Configuration de l'app Django
    ├── urls.py                        # Routage URL de l'application
    │
    ├── models/                        # COUCHE MODÈLE — Schéma de la BDD
    │   ├── __init__.py
    │   ├── client.py                  # Modèle Client (ORM Django → table SQLite)
    │   └── produit.py                 # Modèle Produit
    │
    ├── repositories/                  # COUCHE REPOSITORY — Accès base de données
    │   ├── __init__.py
    │   ├── client_repository.py       # CRUD clients (SELECT, INSERT, DELETE)
    │   └── produit_repository.py      # CRUD produits (SELECT, INSERT, UPDATE, DELETE)
    │
    ├── services/                      # COUCHE SERVICE — Logique métier & validation
    │   ├── __init__.py
    │   ├── client_service.py          # Règles métier clients (validation email, etc.)
    │   └── produit_service.py         # Règles métier produits (validation prix, etc.)
    │
    ├── controllers/                   # COUCHE CONTROLLER — Gestion requêtes HTTP
    │   ├── __init__.py
    │   ├── dashboard_controller.py    # Vue tableau de bord
    │   ├── client_controller.py       # Vues : liste, ajouter, supprimer
    │   └── produit_controller.py      # Vues : liste, ajouter, modifier, supprimer
    │
    ├── migrations/                    # Migrations base de données
    │   ├── __init__.py
    │   └── 0001_initial.py            # Création tables clients et produits
    │
    ├── templates/                     # Templates HTML Django
    │   ├── base/
    │   │   └── layout.html            # Template de base (sidebar, topbar, messages)
    │   ├── dashboard/
    │   │   └── index.html             # Page d'accueil / tableau de bord
    │   ├── clients/
    │   │   ├── liste.html             # Tableau des clients
    │   │   └── ajouter.html           # Formulaire d'ajout client
    │   └── produits/
    │       ├── liste.html             # Tableau des produits
    │       ├── ajouter.html           # Formulaire d'ajout produit
    │       └── modifier.html          # Formulaire de modification produit
    │
    └── static/
        └── css/
            └── style.css              # Styles custom (thème Corporate Luxe)
```

---

## ⚙️ Installation & Lancement

### Prérequis
- Python 3.9 ou supérieur
- pip

### Étapes

```bash
# 1. Cloner ou extraire le projet
cd project/

# 2. Créer un environnement virtuel (recommandé)
python -m venv venv
source venv/bin/activate        # Linux / macOS
# ou :
venv\Scripts\activate           # Windows

# 3. Installer Django
pip install -r requirements.txt

# 4. Appliquer les migrations (crée db.sqlite3)
python manage.py migrate

# 5. (Optionnel) Créer un super-utilisateur pour l'admin Django
python manage.py createsuperuser

# 6. Lancer le serveur de développement
python manage.py runserver

# 7. Ouvrir dans le navigateur
# → http://127.0.0.1:8000/
```

---

## 🌐 URLs de l'application

| URL | Méthode | Description |
|-----|---------|-------------|
| `/` | GET | Tableau de bord |
| `/clients/` | GET | Liste des clients |
| `/clients/ajouter/` | GET | Formulaire ajout client |
| `/clients/ajouter/` | POST | Créer un client |
| `/clients/<id>/supprimer/` | POST | Supprimer un client |
| `/produits/` | GET | Liste des produits |
| `/produits/ajouter/` | GET | Formulaire ajout produit |
| `/produits/ajouter/` | POST | Créer un produit |
| `/produits/<id>/modifier/` | GET | Formulaire modification produit |
| `/produits/<id>/modifier/` | POST | Modifier un produit |
| `/produits/<id>/supprimer/` | POST | Supprimer un produit |
| `/admin/` | GET | Interface d'administration Django |

---

## 🏗️ Architecture en Couches

### Flux complet d'une requête

```
Browser (HTML Form)
       │
       ▼  HTTP Request (GET ou POST)
┌──────────────────────┐
│   CONTROLLER         │  ← Reçoit la requête HTTP
│   client_controller  │  ← Extrait les données du formulaire
│                      │  ← Appelle le Service
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│   SERVICE            │  ← Valide les données (email unique, prix > 0…)
│   client_service     │  ← Applique les règles métier
│                      │  ← Appelle le Repository
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│   REPOSITORY         │  ← Construit la requête SQL via ORM Django
│   client_repository  │  ← Exécute : SELECT / INSERT / UPDATE / DELETE
│                      │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│   SQLite Database    │  ← Stockage persistant des données
│   (db.sqlite3)       │
└──────────────────────┘
           │
           ▼  Résultat (objet Django Model)
┌──────────────────────┐
│   TEMPLATE HTML      │  ← Rendu de la page avec les données
│   (Bootstrap 5)      │  ← Messages flash, formulaires, tableaux
└──────────────────────┘
           │
           ▼  HTTP Response (HTML)
       Browser
```

### Rôle de chaque couche

**Controller** (`controllers/`)
- Reçoit la requête HTTP (GET ou POST)
- Lit les paramètres du formulaire (`request.POST.get(...)`)
- Appelle le Service approprié
- Retourne une réponse : `render(...)` ou `redirect(...)`
- **Ne contient AUCUNE logique métier**

**Service** (`services/`)
- Valide toutes les données (champs obligatoires, formats, règles)
- Applique les règles métier (email unique, prix >= 0, etc.)
- Lève des exceptions typées (`ClientValidationError`) en cas d'erreur
- Appelle le Repository pour la persistence
- **Ne sait pas d'où viennent les données** (HTTP, API, tests...)

**Repository** (`repositories/`)
- Unique point d'accès à la base de données
- Utilise l'ORM Django pour les requêtes SQL
- Opérations pures : `get_all()`, `get_by_id()`, `create()`, `update()`, `delete()`
- **Ne contient aucune logique métier**

---

## 🔒 Sécurité

### Protection CSRF Django
Chaque formulaire POST inclut `{% csrf_token %}` :
```html
<form method="POST" action="...">
  {% csrf_token %}
  <!-- champs du formulaire -->
</form>
```
Django vérifie automatiquement ce token côté serveur (middleware `CsrfViewMiddleware`).
Toute requête POST sans token valide est rejetée avec une erreur 403.

### Bonnes pratiques appliquées
- Pattern PRG (Post/Redirect/Get) : après un POST réussi, on redirige → évite la double soumission
- Suppressions uniquement via POST (jamais GET)
- Validation côté serveur dans le Service (ne jamais faire confiance au client)
- ORM Django protège contre les injections SQL
- Messages flash pour le feedback utilisateur (`django.contrib.messages`)

---

## 📊 Modèles de données

### Client
| Champ | Type | Contraintes |
|-------|------|-------------|
| id | BigAutoField | PK, auto-incrémenté |
| nom | CharField(100) | Obligatoire |
| prenom | CharField(100) | Obligatoire |
| email | EmailField | Obligatoire, **unique** |
| telephone | CharField(20) | Optionnel |
| date_creation | DateTimeField | Auto (now_add) |

### Produit
| Champ | Type | Contraintes |
|-------|------|-------------|
| id | BigAutoField | PK, auto-incrémenté |
| nom | CharField(200) | Obligatoire |
| description | TextField | Optionnel |
| prix | DecimalField(10,2) | Obligatoire, >= 0 |
| quantite | PositiveIntegerField | Default 0 |
| date_creation | DateTimeField | Auto (now_add) |
| date_modification | DateTimeField | Auto (now) |

---

## 🎨 Interface Frontend

- **Framework** : Bootstrap 5.3
- **Icônes** : Bootstrap Icons
- **Polices** : Fraunces (titres, serif) + DM Sans (corps)
- **Thème** : Corporate Luxe — Marine profond, Ivoire, Accent Or
- **Responsive** : Sidebar fixe desktop, adaptée mobile

### Navigation
1. **Dashboard** (`/`) — Statistiques, derniers clients et produits
2. **Clients** (`/clients/`) — Tableau + bouton Ajouter + bouton Supprimer
3. **Produits** (`/produits/`) — Tableau + boutons Ajouter / Modifier / Supprimer

---

## 🛠️ Commandes utiles

```bash
# Créer de nouvelles migrations après modification des modèles
python manage.py makemigrations

# Appliquer les migrations
python manage.py migrate

# Ouvrir le shell Django (pour tester l'ORM)
python manage.py shell

# Vider la base de données (attention !)
python manage.py flush

# Accéder à l'admin Django
# → http://127.0.0.1:8000/admin/
```

---

## 🧪 Test via le shell Django

```python
python manage.py shell

# Importer les couches
from gestion_app.services import ClientService, ProduitService

# Créer un client
client = ClientService.ajouter_client("Dupont", "Marie", "marie@test.fr", "0612345678")
print(client.nom_complet)  # "Marie Dupont"

# Lister les clients
for c in ClientService.lister_clients():
    print(c)

# Créer un produit
produit = ProduitService.ajouter_produit("Clavier", "Mécanique RGB", "89.99", "50")
print(produit.valeur_stock)  # Decimal('4499.50')

# Statistiques
print(ProduitService.statistiques())
# {'total': 1, 'en_stock': 1, 'valeur_stock': Decimal('4499.50')}
```
