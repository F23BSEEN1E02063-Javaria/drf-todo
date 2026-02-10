from django.shortcuts import redirect, render
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login as auth_login, logout
# from job.models import CustomUser
# Create your views here.
# @login_required
def home(request):
    return render(request,'home.html', {'user': request.user})

def signup(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        pass1 = request.POST.get("pass1")
        pass2 = request.POST.get("pass2")
        # role = request.POST.get("role")

        if pass1 != pass2:
            return HttpResponse("Passwords do not match")

        if User.objects.filter(username=username).exists():
            return HttpResponse("Username already exists")

        if User.objects.filter(email=email).exists():
            return HttpResponse("Email already exists")

        user = User.objects.create_user(
            username=username,
            email=email,
            password=pass1
        )
        user.save()
        

        return redirect('login')
    return render(request,'signup.html')

def login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
           auth_login(request, user)
           return redirect('home')
        else:
            return HttpResponse("Invalid username or password")

    return render(request, 'login.html') 

def logout(request):
    logout(request)
    return render(request,'logout.html')
            
            
        