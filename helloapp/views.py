from django.shortcuts import render , redirect
from django.http import HttpResponse
from django.core.mail import send_mail
from django.conf import settings
from.models import Student
from .models import Category, Product
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages


# Create your views here.

def homepage(request):
        return render(request , "home.html")

def aboutpage(request):
        return render(request , "about.html")

def shoppage(request):
        return render(request , "shop.html")

def contactpage(request):
        return render(request , "contact.html")

def saveSession (request):
       request.session.set_expiry(10)
       request.session['username'] = 'het'
       return HttpResponse("session Create")

def getSession (request):
    if request.session.has_key('username'): 
       msg = request.session['username']
       return HttpResponse(msg)
    else:
        return HttpResponse('session not present')

def deleteSession (request):
       request.session['username']='het'
       return HttpResponse("session deleted")

def loginpage(request):
       return render(request, "login.html")

def loginprocess(request):
       txt1 = request.POST['Email']
       request.session['myEmail'] = txt1
       return redirect(dashboard)

def dashboard(request):
       if request.session.has_key('myEmail'):
              return render(request,"dashboard.html")
       else:
              return redirect(loginpage)
       
def logout(request):
       del request.session['myEmail']
       return redirect(loginpage)        

def result(request):
   if request.method == "POST": 
        x=int(request.POST["txt4"])
        y=int(request.POST["txt5"])
        z=int(request.POST["txt6"])
        w=x+y+z
        prc = w/3

        h=''
        if prc>80:
                h='A grade'

        elif prc>70:
                h='B grade'
        
        else :
                h='C grade'

        msg= " Physics marks: ",x, "   Chemistry marks: ",y , " Maths marks:  ",z

        return render(request , 'ans.html' , {'myx':x ,'myy':y , 'myz':z , 'myw':w ,'myprc':prc , 'myh':h})
   return render(request, 'result.html')

def contactprocess(request):
        p=int(request.POST["txt1"])
        c=int(request.POST["txt2"])
        m=int(request.POST["txt3"])
        t=p+c+m
        pr = t/3

        a=''
        if pr>80:
                a='A grade'

        elif pr>70:
                a='B grade'
        
        else :
                a='C grade'

        msg= " Physics marks: ",p, "   Chemistry marks: ",c , " Maths marks:  ",m

        return render(request , 'ans1.html' , {'myp':p ,'myc':c , 'mym':m , 'myt':t ,'mypr':pr , 'mya':a})

def mailsenddemo(request):
        subject = 'Django Mail Demo'
        message = ' Hello How are you ?'
        email_from = settings.EMAIL_HOST_USER
        recipient_list = ['patelhet6527@gmail.com',]
        send_mail( subject, message, email_from, recipient_list )
        return HttpResponse("Mail Sent")

def contactpageview(request):
        return render(request, 'contact2.html')
def mailsendprocess(request):
        subject = request.POST['txt2']
        message = request.POST['txt3']
        recipient_list = [request.POST['txt1'],]
        email_from = settings.EMAIL_HOST_USER
        send_mail( subject, message, email_from, recipient_list )
        return HttpResponse("Mail Sent")

def addstudent(request):
       return render(request, 'add-student.html')

def addstudentprocess(request):
       txt1 = request.POST['txt1']
       txt2 = request.POST['txt2']
       txt3 = request.POST['txt3']
       txt4 = request.POST['txt4']

       
       Student.objects.create(name=txt1 , mobile= txt2 , email = txt3 , address = txt4)
       return HttpResponse("thank you")


def display(request):
       mystudentlist= Student.objects.all()
       return render(request,'display-student.html',{'mydata':mystudentlist})

def delete_student(request ,id):
       Student.objects.get(id=id).delete()
       return redirect('display')

def register_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('register')

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        messages.success(request, "Registration Successful")
        return redirect('login')

    return render(request, 'userregister.html')


def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, "Invalid Username or Password")

    return render(request, 'userlogin.html')


def home_view(request):
    if not request.user.is_authenticated:
        return redirect('login')

    return render(request, 'userhome.html')


def logout_view(request):
    
    return redirect('login')



def add_category(request):
    if request.method == "POST":
        txt1 = request.POST['txt1']
        Category.objects.create(title=txt1)
        return redirect('add_category')
    return render(request, 'add-category.html')

def display_category(request):
    categorylist = Category.objects.all()
    return render(request, 'display-category.html', {'category': categorylist})

def delete_category(request, id):
    Category.objects.get(id=id).delete()
    return redirect('display_category')