from django.urls import path
from . import views

#url lien ket 
urlpatterns =[
    path('', views.home, name = 'home.html'), #url lien ket voi trang home
    path('home/', views.home_after_login, name='home_after_login'),
    path('register/', views.register, name = 'register'),
    path('login/', views.login_user, name= 'login'),
    path('logout', views.logout_user, name= 'logout'),
  

    #Dashboard
    path('admin-dashboard/', views.admin_dashboard, name= 'admin_dashboard'),
    path('user-dashboard/', views.user_dashboard, name= 'user_dashboard'),
]

