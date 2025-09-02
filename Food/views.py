from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def Biryani(request):
    return HttpResponse('Biryani is the specail dish')
def Kabab (request):
    return HttpResponse('Kabab is the starter')
