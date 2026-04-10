from django.shortcuts import render
from django.http import HttpResponse

def show_list(request):
    return HttpResponse("<h1>Shows Page</h1>")
# Create your views here.
