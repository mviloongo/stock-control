from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('ajout/', views.ajout_stock, name='ajout'),
    path('fin/', views.fin_journee, name='fin'),
    path('produit/', views.ajouter_produit, name='produit'),
    path('historique/', views.historique, name='historique'),
    path('produit/ajouter/', views.ajouter_produit, name='ajouter_produit'),
    path('produit/modifier/<int:id>/', views.modifier_produit, name='modifier_produit'),
    path('produit/supprimer/<int:id>/', views.supprimer_produit, name='supprimer_produit'),
]