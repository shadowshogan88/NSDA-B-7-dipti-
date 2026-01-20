from django.shortcuts import render

def register(request):
    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        full_name = request.POST.get('full_name')
        full_name = request.POST.get('full_name')
    
    return render(request, 'register.html')

def login(request):
    
    return render(request, 'login.html')

def home(request):
    
    return render(request, 'home.html')
