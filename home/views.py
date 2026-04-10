from django.shortcuts import render
from django.http import HttpResponse,JsonResponse

# Create your views here.
def home(request):
    print("thi is home function")
    return HttpResponse("Hello I am home")


def homedata(request):
    data={
        'name':'Ram',
        'address':'Kathmandu',
    }
    return JsonResponse(data)

