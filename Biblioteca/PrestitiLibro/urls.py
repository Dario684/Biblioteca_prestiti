from django.urls import path

from . import views

urlpatterns = [
    path('',views.home, name = 'home'),
    path('catalogo/', views.lista_catalogo, name='catalogo'),
    path('prestiti/', views.prestiti_utente, name ='prestiti'),
    path('utenti/',views.lista_utenti, name = "utenti"),
    path('richiedi_prestito/<int:libro_id>/', views.richiedi_prestito, name="richiedi prestito"),
    path('restituisci_prestito/<int:prestito_id>/', views.restituisci_prestito, name="restituisci prestito"),
    path('registrazione/', views.registrazione, name = "registrazione")
]