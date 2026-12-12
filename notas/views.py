from django.http import HttpResponse


def inicio(request):
    return HttpResponse("<h1>Mis notas</h1><p>Tu espacio para pensar.</p><footer>Notas Colab 226</footer>")
