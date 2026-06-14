"""
URLs racine du projet.
Dirige les requêtes vers les URLs de l'application.
"""

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # Toutes les URLs de l'application sont préfixées ici
    path('', include('gestion_app.urls')),
]
