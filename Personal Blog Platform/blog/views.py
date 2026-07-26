from django.shortcuts import render
from django.http import HttpResponse
import datetime
from django.core.mail import send_mail
from django.conf import settings
def welcome(request):
    return HttpResponse("Welcome To Django")

def time(request):
    t = datetime.datetime.now()
    return HttpResponse(f"Current Date Time: {t}")

def blog_int(request, id):
    return HttpResponse(f"Blog ID: {id}")

def blog_name(request, name):
    return HttpResponse(f"Blog Name: {name}")

def blog_slug(request, enroll):
    return HttpResponse(f"Blog Slug: {enroll}")

def DEMO(request):
    msg = "Helloo From HTML Template Rendering"
    return render(request,'index.html',{'msg':msg})

def about(request):
    return render (request,'about.html',{
        'blog_author' : 'Darshil',
        'blog_title' : 'Python Framework',
        'date' : datetime.datetime.now()
    })

def post_title(request):
    post_title = [
        {'title' : 'title1','recent':True},
        {'title' : 'title2','recent':False},
        {'title' : 'title3','recent':True},
        {'title' : 'title4','recent':False},
    ]
    return render(request,'post_details.html',{'Title': post_title})

def home(request):
    return render(request,'home.html')

def Mail(request):
    send_mail(
        subject="Test Email From Django",
        message="Hello Msg",
        from_email= settings.EMAIL_HOST_USER,
        recipient_list=["Romit@gmail.com"]
    )
    return render(request,'base.html')