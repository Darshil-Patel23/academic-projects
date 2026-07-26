from django.contrib import admin
from django.urls import path
from blog import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('Welcome', views.welcome),
    path('time', views.time),
    path('blog/<int:id>/', views.blog_int),
    path('blog/<slug:enroll>/', views.blog_slug),
    path('blog/<str:name>/', views.blog_name),
    path('DEMO',views.DEMO),
    path('about',views.about),
    path('post_detail',views.post_title),
    path('home',views.home),
    path('mail',views.Mail),
]