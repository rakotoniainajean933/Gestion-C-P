"""
Migration initiale : crée les tables clients et produits en SQLite.
Générée automatiquement par Django (makemigrations).
"""

import django.core.validators
import django.db.models.deletion
from decimal import Decimal
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        # Création de la table clients
        migrations.CreateModel(
            name='Client',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('nom', models.CharField(help_text='Nom de famille du client', max_length=100, verbose_name='Nom')),
                ('prenom', models.CharField(help_text='Prénom du client', max_length=100, verbose_name='Prénom')),
                ('email', models.EmailField(help_text='Adresse email (doit être unique)', max_length=254, unique=True, verbose_name='Email')),
                ('telephone', models.CharField(blank=True, help_text='Numéro de téléphone (optionnel)', max_length=20, verbose_name='Téléphone')),
                ('date_creation', models.DateTimeField(auto_now_add=True, verbose_name='Date de création')),
            ],
            options={
                'verbose_name': 'Client',
                'verbose_name_plural': 'Clients',
                'db_table': 'clients',
                'ordering': ['-date_creation'],
            },
        ),
        # Création de la table produits
        migrations.CreateModel(
            name='Produit',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('nom', models.CharField(max_length=200, verbose_name='Nom du produit')),
                ('description', models.TextField(blank=True, verbose_name='Description')),
                ('prix', models.DecimalField(
                    decimal_places=2,
                    max_digits=10,
                    validators=[django.core.validators.MinValueValidator(Decimal('0.00'))],
                    verbose_name='Prix (€)'
                )),
                ('quantite', models.PositiveIntegerField(default=0, verbose_name='Quantité en stock')),
                ('date_creation', models.DateTimeField(auto_now_add=True, verbose_name='Date de création')),
                ('date_modification', models.DateTimeField(auto_now=True, verbose_name='Dernière modification')),
            ],
            options={
                'verbose_name': 'Produit',
                'verbose_name_plural': 'Produits',
                'db_table': 'produits',
                'ordering': ['-date_creation'],
            },
        ),
    ]
