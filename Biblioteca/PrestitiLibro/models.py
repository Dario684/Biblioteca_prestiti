from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Catalogo(models.Model):
    titolo = models.CharField(max_length=50)
    autore = models.CharField(max_length=40)
    data_pubblicazione = models.DateField()
    disponibilità = models.BooleanField(default = True)

    def __str__(self):
        return self.titolo

class Prestiti(models.Model):
    utente_id = models.ForeignKey(User, on_delete=models.CASCADE)
    catalogo_id = models.ForeignKey(Catalogo, on_delete=models.CASCADE)
    data_prestito = models.DateField()
    data_scadenza = models.DateField()
    data_restituzione = models.DateField(null=True, blank = True)
    restituito = models.BooleanField(default = False)

    def __str__(self):
        return f"Prestito di {self.catalogo_id.titolo} a {self.utente_id.username} ({self.data_prestito})"