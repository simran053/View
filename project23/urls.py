"""
URL configuration for project23 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from app.views import *
from django.views.generic import TemplateView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('fbv_string/',fbv_string,name='fbv_string'),
    path('Cbv_string/',Cbv_string.as_view(),name='Cbv_string'),
    path('htmlbyfbv/',htmlbyfbv,name='htmlbyfbv'),
    path('HtmlbyCBV/',HtmlbyCBV.as_view(),name='HtmlbyCBV'),
    path('insertbyfbv/',insertbyfbv,name='insertbyfbv'),
    path('insertbyCBV/',insertbyCBV.as_view(),name='insertbyCBV'),
    path('direct/',TemplateView.as_view(template_name='direct.html'),name='direct'),
]
