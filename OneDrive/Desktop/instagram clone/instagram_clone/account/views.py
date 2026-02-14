from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from .models import Profile
from datetime import date
from django.contrib import messages


def signup(request):
    if request.method == "POST":

        email = request.POST["email"]
        password = request.POST["password"]
        fullname = request.POST["fullname"]
        username = request.POST["username"]

        month = request.POST["month"]
        day = request.POST["day"]
        year = request.POST["year"]

       
        if not email or not password or not fullname or not username:
            messages.error(request,"All fields are required")
            return redirect("signup")

        
        if User.objects.filter(username=username).exists():
            messages.error(request,"Username already exists")
            return redirect("signup")

        if User.objects.filter(email=email).exists():
            messages.error(request,"Email already registered")
            return redirect("signup")

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        Profile.objects.create(
            user=user,
            full_name=fullname,
            birth_date=date(int(year), int(month), int(day))
        )

        messages.success(request,"Account created successfully")
        return redirect("login")

    return render(request,'signup.html')


def login_view(request):
    if request.method == "POST":

        username_or_email = request.POST["username"]
        password = request.POST["password"]

        if '@' in username_or_email:
            try:
                user_obj=User.objects.get(email=username_or_email)
                username=user_obj.username
            except User.DoesNotExist:
                messages.error(request,"invalid email or password")
                return redirect("login")
        else:
            username=username_or_email

        user = authenticate(request, username=username, password=password)

        if user is None:
            messages.error(request,"Invalid username or password")
            return redirect("login")

        login(request,user)
        return redirect("home")

    return render(request,'login.html')



def logout_view(request):
    logout(request)
    return redirect("login")
