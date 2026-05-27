from django.shortcuts import render
# Create your views here.
from django.http import HttpResponse, JsonResponse


# http://127.0.0.1:8000/user/message
#http://127.0.0.1:8000/user/data
from django.http import HttpResponse, JsonResponse

def greet(request):
    return HttpResponse("HI MOKSHA")

def get_name(request):
    return HttpResponse("MY NAME IS MOKSHA")

def data(request):
    data = [
        {
            "name": "MOKSHA",
            "age": 20,
            "gender": "Female"
        }
    ]
    return JsonResponse(data, safe=False)




"""
    http://127.0.0.1:8000/user/data
response format:::
{
    {
        "name":"MOKSHA",
        "age":20,
        "gender":"Female"
    }
}  
"""
