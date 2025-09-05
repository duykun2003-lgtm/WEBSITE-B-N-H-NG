# product/views.py
from django.shortcuts import render

def home(request):
    return render(request, 'web2/home.html')
def sp(request):
    return render(request, 'web2/sp.html')
def pk(request):
    return render(request, 'web2/pk.html')
def km(request):
    return render(request, 'web2/km.html')
def lh(request):
    return render(request, 'web2/lh.html')