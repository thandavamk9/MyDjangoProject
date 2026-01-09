import http
from django.shortcuts import render
from django.http import HttpResponse,HttpResponseNotFound

# Create your views here.
def Blogsposts(request):
    return HttpResponse("welcome to newwebsite!")

# def Home_page(request):
#     return HttpResponse("Welcome to home page ...!")

# def python_Intro(request):
#     return HttpResponse("it's python intro page ")

# def dJangoBasic(request):
#     return HttpResponse("it contains Django basics")
def Site(request, element):
    if element == "Django":
        res="this page contians Django course...!"
    elif element=="course":
        res="there are no. of courses... !"
    else:
        return HttpResponseNotFound("<<<<<<<<<<<<<503 error>>>>>>>>>>")
    return HttpResponse(res)

def Blogpost(request,blog):
    if blog=="Home_page":
        res = "Welcome to home page ...!"
    elif blog=="python_Intro":
        res = "it's python intro page "
    elif blog=="dJangoBasic":
        res="it contains Django basics"
    else:
        return HttpResponseNotFound("please enter proper url...!")
    
    return HttpResponse(res)

def App(request, parm):
    if parm == "student":
        res = "Welcome Student name Krishna ...!"
    elif parm == "emp":
        res = "Employee from xyz company...!"
    else:
        return HttpResponseNotFound("Not found 404 error... please check the url....!")
    
    return HttpResponse(res)

def BlogPostNumber(request, blog):
    return HttpResponse(blog)