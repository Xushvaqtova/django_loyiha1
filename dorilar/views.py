from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def dori_nomi(request):
    return HttpResponse('Parasetamol')


def get_name(request):
    return HttpResponse('Sevinch')
