from django.http import HttpResponse


def inicio(request):
    return HttpResponse("<h1>Mis notas</h1><p>Organiza tus ideas.</p>")