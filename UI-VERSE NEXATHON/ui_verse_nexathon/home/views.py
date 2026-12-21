from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def home(request):
    return render(request, "home.html", {"name": "UI VERSE NEXATHON- HOME PAGE"})

def about(request):
    return render(request, "about.html", {"about": "UI VERSE NEXATHON- ABOUT PAGE"})

def contact(request):
    return render(request, "contact.html", {"contact": "UI VERSE NEXATHON- CONTACT PAGE"})

def services(request):
    return render(request, "services.html", {"services": "UI VERSE NEXATHON- SERVICES PAGE"})

def products(request):
    return render(request, "products.html", {"products": "UI VERSE NEXATHON- PRODUCTS PAGE"})