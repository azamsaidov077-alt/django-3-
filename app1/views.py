from django.shortcuts import render
from django.http import HttpResponse

def salom(request):
    return HttpResponse("assalom aleykum project 3 ga")
def yosh(request):
    return HttpResponse("siz yoshingiz 20 da")
def kvadrat(request):
    son=6
    return HttpResponse(f"{son} ning kvadrati = {son**2}")


