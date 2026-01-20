from django.shortcuts import render, redirect
from myApp.models import AuthUserModel

def login_view(request):
    return render(request, 'myApp/login.html')

def signup_view(request):

    if request.method =="POST":
        username =request.POST.get('username')
        full_name =request.POST.get('full_name')
        email =request.POST.get('email')
        password =request.POST.get('password')
        confirmPassword =request.POST.get('confirmPassword')

        if password == confirmPassword:
            AuthUserModel.objects.create_user(
                username=username,
                full_name=full_name,
                email=email,
                password=password,
            )
            return redirect('login')

    return render(request, 'myApp/signup.html')
