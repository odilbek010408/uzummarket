from django.shortcuts import render
from .models import Uzum
def navigation(request):
    return render(request, 'navigation.html')


def footer(request):
    return render(request, 'footer.html')


def index(request):
    uzumlar = Uzum.objects.all()
    return render(request, 'index.html', {'uzumlar': uzumlar})