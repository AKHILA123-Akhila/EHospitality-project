from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return render(request, 'home.html')

def dashboard(request):
    return HttpResponse("Welcome to the E-Hospitality Dashboard")
