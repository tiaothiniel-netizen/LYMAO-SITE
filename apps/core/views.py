from django.shortcuts import get_object_or_404, render

from apps.news.models import Actualite

from .models import InformationPage


def home(request):
    recentes = Actualite.objects.all()[:3]  # 3 dernières pour l'accueil
    return render(request, "core/home.html", {"recentes": recentes})


def apropos(request):
    return render(request, "core/apropos.html")


def information_page(request, slug):
    page = get_object_or_404(InformationPage, slug=slug)
    return render(request, "core/information_page.html", {"page": page})
