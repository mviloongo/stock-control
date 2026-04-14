from django.shortcuts import render, redirect, get_object_or_404
from .models import *
from django.db.models import Sum
from django.utils.dateparse import parse_date


# =========================
# DASHBOARD
# =========================
def dashboard(request):
    produits = Produit.objects.all()
    return render(request, 'gestion/dashboard.html', {'produits': produits})


# =========================
# AJOUT STOCK (ENTRÉE)
# =========================
def ajout_stock(request):
    produits = Produit.objects.all()

    if request.method == "POST":
        for p in produits:
            qte = int(request.POST.get(f"p_{p.id}", 0))

            if qte > 0:
                p.stock += qte
                p.save()

                MouvementStock.objects.create(
                    produit=p,
                    type='entree',
                    quantite=qte
                )

        return redirect('dashboard')

    return render(request, 'gestion/ajout.html', {'produits': produits})


# =========================
# FIN JOURNÉE (INVENTAIRE + VENTES)
# =========================
def fin_journee(request):
    produits = Produit.objects.all()

    if request.method == "POST":

        caisse_reelle = int(request.POST.get("caisse"))

        resultats = []
        total_attendu = 0

        for p in produits:
            stock_fin = int(request.POST.get(f"p_{p.id}", 0))

            stock_depart = p.stock

            ventes = stock_depart - stock_fin

            # mise à jour stock
            p.stock = stock_fin
            p.save()

            MouvementStock.objects.create(
                produit=p,
                type='inventaire',
                quantite=stock_fin
            )

            MouvementStock.objects.create(
                produit=p,
                type='sortie',
                quantite=ventes
            )

            montant = ventes * p.prix
            total_attendu += montant

            resultats.append({
                'nom': p.nom,
                'ventes': ventes,
                'montant': montant,
                'stock_fin': stock_fin
            })

        # 💰 CALCUL FINAL
        ecart = caisse_reelle - total_attendu

        return render(request, 'gestion/resultat.html', {
            'resultats': resultats,
            'caisse_reelle': caisse_reelle,
            'total_attendu': total_attendu,
            'ecart': ecart
        })

    return render(request, 'gestion/fin.html', {'produits': produits})

# =========================
# AJOUT PRODUIT
# =========================
def ajouter_produit(request):
    if request.method == "POST":
        nom = request.POST.get("nom")
        prix = int(request.POST.get("prix"))
        stock = int(request.POST.get("stock", 0))

        Produit.objects.create(nom=nom, prix=prix, stock=stock)
        return redirect('dashboard')

    return render(request, 'gestion/produit.html')

# =========================
# HISTORIQUE
# =========================


def historique(request):
    mouvements = MouvementStock.objects.all().order_by('-date')

    date_debut = request.GET.get('debut')
    date_fin = request.GET.get('fin')

    if date_debut:
        mouvements = mouvements.filter(date__date__gte=date_debut)

    if date_fin:
        mouvements = mouvements.filter(date__date__lte=date_fin)

    return render(request, 'gestion/historique.html', {
        'mouvements': mouvements
    })

def produit_list(request):
    produits = Produit.objects.all()
    return render(request, 'gestion/produit.html', {'produits': produits})

def supprimer_produit(request, id):
    p = get_object_or_404(Produit, id=id)
    p.delete()
    return redirect('dashboard')

def modifier_produit(request, id):
    p = get_object_or_404(Produit, id=id)

    if request.method == "POST":
        p.nom = request.POST.get("nom")
        p.prix = int(request.POST.get("prix"))
        p.stock = int(request.POST.get("stock"))
        p.save()
        return redirect('dashboard')

    return render(request, 'gestion/produit.html', {'p': p})