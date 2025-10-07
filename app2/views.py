from django.shortcuts import render
from django.http import HttpResponse

def juft(request):
    juftlar=[i for i in range(2,11,6)]
    return HttpResponse(f" juft sonlar {juftlar}")
def toq(request):
    toqlar=[i for  i in range(1,24,4)]
    return HttpResponse(f" toq sonlar {toqlar}")
def max_son(request):
    sonlar=[12,43,646,76,834,85]
    return HttpResponse(f" max son {max(sonlar)}")

