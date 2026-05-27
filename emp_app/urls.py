from django.urls import path
from .views import greet, get_name, data
#http://127.0.0.1:8000/user/data/
#http://127.0.0.1:8000/user/name/
#http://127.0.0.1:8000/user/greet/
urlpatterns = [
    path('greet/', greet),
    path('name/', get_name),
    path('data/', data),
]