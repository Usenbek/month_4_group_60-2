from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request, 'base.html')

def Tovari(request):
    return render(request, 'veshi_spisok.html')

def about(request):
    return render