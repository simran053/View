from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
from django.views.generic import View
from app.forms import *

#Returning string as Response by using FBV

def fbv_string(request):
    return HttpResponse('<h1> This is fbv_string </h1>')


#Returning string as Response by using CBV

class Cbv_string(View):
    def get(self,request):
        return HttpResponse('<h1> This is Cbv_string </h1>')
    


#Rendering Html by using FBV

def htmlbyfbv(request):
    return render(request,'htmlbyfbv.html')



#Rendering Html by using CBV

class HtmlbyCBV(View):
    def get(self,request):
        return render(request,'HtmlbyCBV.html')
    


#Insert data by using FBV


def insertbyfbv(request):
    ESMFO=SchoolMF()
    d={'ESMFO':ESMFO}
    if request.method=='POST':
        SMFDO=SchoolMF(request.POST)
        if SMFDO.is_valid():
            SMFDO.save()
            return HttpResponse('Data Done')
    return render(request,'insertbyfbv.html',d)
        



#Insert data by using CBV

class insertbyCBV(View):
    def get(self,request):
        ESMFO=SchoolMF()
        d={'ESMFO':ESMFO}
        return render(request,'insertbyCBV.html',d)
    def post(self,request):
        SMFDO=SchoolMF(request.POST)
        if SMFDO.is_valid():
            SMFDO.save()
            return HttpResponse('Data Done')