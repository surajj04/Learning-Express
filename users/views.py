from django.shortcuts import render


# Create your views here.
def login(request):
    return render(request, 'auth/login.html')


def sign_up(request):
    return render(request, 'auth/signup.html')
