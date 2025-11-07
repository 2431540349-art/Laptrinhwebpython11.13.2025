from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from .forms import Registerform
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView

# duong dan toi trang chu
def home(request):
    return render(request, 'home.html') 

# view dang ky & dang nhap user

# Dang ky
def register(request):
    if request.method == 'POST':
        form = Registerform(request.POST)
        if form.is_valid():
            user = User.objects.create_user(
                username= form.cleaned_data['username'],
                email= form.cleaned_data['email'],
                password= form.cleaned_data['password']
            )
            return redirect('login')
    else: 
        form = Registerform()
    return render(request, 'register.html', {'form':form})

# Dang nhap user
def login_user(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username = username, password = password)

        if user is not None:
            login(request, user)
            return redirect('user_dashboard')
        else:
            return render(request, 'login.html', {'error': 'Sai tai khaon hoac mat khau'})
    return render(request, 'login.html')

# Dang xuat user
def logout_user(request):
    logout(request)
    return redirect('home.html')

#Tao dashboard cho admin va user Đoạn @login_required giúp chỉ người đăng nhập mới xem được.

@login_required
def admin_dashboard(request):
    if not request.user.is_staff:
        return redirect('user_dashboard')
    return render(request, 'admin_dashboard.html')

@login_required
def user_dashboard(request):
    return render(request, 'user_dashboard.html')

@login_required
def home_after_login(request):
    return render(request, "home.html")

class userloginview(LoginView):
    template_name = 'accounts/login.html'
    redirect_authenticated_user = True


