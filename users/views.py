from django.shortcuts import render
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from .forms import Registerform, LoginForm
from django.contrib.auth.decorators import login_required




# Create your views here.
def register(request):
    if request.method == 'GET':
        formo = Registerform()
        return render(request, 'accounts/register.html', {'formo': formo})
    elif request.method == 'POST':
        formo = Registerform(request.POST)
        if formo.is_valid():
            formo.cleaned_data.__delitem__('confirm_password')
            User.objects.create_user(**formo.cleaned_data)
            return HttpResponse('регистрация успешна')
        return HttpResponse('регистрация провалена')

def login_view(request):
    if request.method == 'GET':
        formo = LoginForm()
        return render(request, 'accounts/login.html', {'formo': formo})
    elif request.method == 'POST':
        formo = LoginForm(request.POST)
        if formo.is_valid():
            user = authenticate(**formo.cleaned_data)
            login(request, user)
            return HttpResponse('вы вошли')
@login_required
def logout_view(request):
    if request.method == 'GET':
        logout(request)
        return HttpResponse('вы вышли')