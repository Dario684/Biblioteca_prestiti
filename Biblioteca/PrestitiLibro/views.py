from django.shortcuts import render,get_object_or_404,redirect
from .models import Catalogo,Prestiti
from django.contrib.auth.models import User
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from datetime import datetime, timedelta
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
# Create your views here.

def home(request):
    return render(request, 'PrestitiLibro/base.html')

def lista_catalogo(request):
    query = request.GET.get('q', '')
    cataloghi = Catalogo.objects.all()
    if query:
        cataloghi = cataloghi.filter(titolo__icontains=query) | cataloghi.filter(autore__icontains=query)
    cataloghi = cataloghi.order_by('titolo')
    return render(request, 'PrestitiLibro/lista_catalogo.html', {'cataloghi': cataloghi, 'query': query})

def lista_utenti(request):
    utenti = User.objects.all()
    return render(request, 'PrestitiLibro/lista_utenti.html', {'utenti': utenti})
@login_required
def prestiti_utente(request):
    prestiti = Prestiti.objects.filter(utente_id=request.user).order_by('-data_prestito')
    return render(request, 'PrestitiLibro/prestiti_utente.html', {'prestiti': prestiti})

@login_required
def richiedi_prestito(request, libro_id):  # Cambiato nome parametro per chiarezza
    libro = get_object_or_404(Catalogo, id=libro_id)
    if libro.disponibilità:
        Prestiti.objects.create(
            utente_id=request.user, 
            catalogo_id=libro,
            data_prestito=datetime.now().date(),
            data_scadenza=datetime.now().date() + timedelta(days=14),
            restituito=False
        )
        libro.disponibilità = False  # Imposta il libro come non disponibile
        messages.success(request, f"Prestito di '{libro.titolo}' richiesto con successo!")
    else:
        messages.error(request, "Questo libro non è disponibile.")
        libro.save()
    return redirect('prestiti')
@login_required
def restituisci_prestito(request, prestito_id):
    prestito = get_object_or_404(Prestiti, id=prestito_id, utente=request.user)
    if not prestito.restituito:
        prestito.restituito=True
        prestito.data_restituzione = datetime.now().date()
        prestito.catalogo_id.disponibilità = True  # Rende il libro nuovamente disponibile
        prestito.catalogo_id.save()
        prestito.save()
    return redirect('prestiti')

def registrazione(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Registrazione completata! Ora puoi accedere.')
            return redirect('login')
        else:
            messages.error(request, 'Errore nella registrazione. Correggi i dati.')
    else:
        form = UserCreationForm()
    return render(request, 'PrestitiLibro/registration/registrazione.html', {'form': form})