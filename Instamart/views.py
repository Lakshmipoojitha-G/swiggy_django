from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def Chips(request):
    return HttpResponse('Chips are crunchy')
def Dairymilk(request):
    return HttpResponse('Everyone likes to eat Dairy milk chocolate')