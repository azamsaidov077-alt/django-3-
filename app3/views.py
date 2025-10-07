from django.shortcuts import render
from django.http import HttpResponse
def salom1(request):
    return HttpResponse("salom, azam!")
def yigindi(request):
    a,b=10,25
    return HttpResponse(f"{a}+{b}={a+b}")
def matn_uzunligi(request):
    matn='django kuchli framework'
    return HttpResponse(f"matn uzunligi {len(matn)} ta belgi")