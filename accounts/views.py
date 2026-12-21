from django.shortcuts import render

# Create your views here.

from django.http import HttpResponse
def home(request):
    return HttpResponse("Welcome to the Doctor Finder App!")

def about(request):
    return HttpResponse("This is the about page of the Doctor Finder App.")

def services(request):
    return HttpResponse("This is the services page of the Doctor Finder App.")

def contactus(request):
    return HttpResponse("This is the contact us page of the Doctor Finder App.")