from django.http import HttpResponse
from notas.models import Nota

def inicio(request):
    notas = Nota.objects.count()
    return HttpResponse(
        f"<h1>Notas Colab</h1><p>Tus ideas, en orden.</p>"
        f"<p>Notas Guardadas:{notas}</p>"
        "<footer>Notas Colab 226</footer>"
        "<p>Tus ideas en orden.</p>"
    )
