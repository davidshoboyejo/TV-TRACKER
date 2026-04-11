from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return render(request, 'base.html',)

def index(request):
    return render(request, 'home.html')

# Create your views here.
