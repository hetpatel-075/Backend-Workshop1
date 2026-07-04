from django.urls import path
from . import views

urlpatterns = [
    path('' , views.homepage),
    path('home', views.homepage),
    path('about', views.aboutpage),
    path('contact', views.contactpage),
    path('shop', views.shoppage),
    path('contactprocess',views.contactprocess ),
    path('result',views.result),
    path('saveSession',views.saveSession),
    path('getSession', views.getSession),
    path('deleteSession',views.deleteSession),
    path('loginpage',views.loginpage),
    path('loginprocess',views.loginprocess),
    path('dashboard',views.dashboard),
    path('logout',views.logout),
    path('mail',views.mailsenddemo),
    path('contactview', views.contactpageview,name='contact'),
    path('process', views.mailsendprocess,name='contact'),
    path('addstudent',views.addstudent),
    path('addstudentprocess', views.addstudentprocess),

    path('display',views.display, name='display'),
    path('delete-student/<int:id>/', views.delete_student),

    path('userlogin', views.login_view, name='login'),
    path('userregister/', views.register_view, name='register'),
    path('userhome/', views.home_view, name='home'),
    path('userlogout/', views.logout_view, name='logout'),


   
    path('add-category/', views.add_category, name='add_category'),
    path('display-category/', views.display_category, name='display_category'),
    path('delete-category/<int:id>/', views.delete_category, name='delete_category'),
    
]

    

