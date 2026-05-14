from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("apropos/", views.apropos, name="apropos"),
    path("informations/<slug:slug>/", views.information_page, name="information_page"),
]
