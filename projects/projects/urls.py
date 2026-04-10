"""
URL configuration for projects project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""


from django.contrib import admin
from django.urls import path
from django.http import HttpResponse, HttpRequest

def home_view(request: HttpRequest):
    return HttpResponse('''
        <h1>Django Loyihasi</h1>
        <p>Quyidagi manzillarni URL qatoriga yozing:</p>
        <ul>
            <li><b>/about</b> - Biz haqimizda</li>
            <li><b>/profil</b> - Profil sahifasi</li>
            <li><b>/services</b> - Xizmatlar</li>
            <li><b>/contact</b> - Bog'lanish</li>
            <li><b>/gallery</b> - Galereya</li>
        </ul>
    ''')

def about_view(request: HttpRequest):
    return HttpResponse('<h1>Biz haqimizda</h1>')

def profil_view(request: HttpRequest):
    return HttpResponse('<h1>Profil sahifasi</h1>')

def services_view(request: HttpRequest):
    return HttpResponse('<h1>Xizmatlar    Telegram: @A_ABDUAZIM </h1>')


def contact_view(request: HttpRequest):
    return HttpResponse('<h1>Aloqa: +998 77 419 22 11</h1>')

def gallery_view(request: HttpRequest):
    return HttpResponse('<h1>Galereya</h1>')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home_view),
    path('about/', about_view),
    path('profil/', profil_view),
    path('services/', services_view),
    path('contact/', contact_view),
    path('gallery/', gallery_view),
]