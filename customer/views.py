
from django.shortcuts import render


def register(request):
    return render(request, 'customer/register.html')


def login(request):
    return render(request, 'customer/login.html')
