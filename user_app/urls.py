from django.urls import path
from user_app.views import *

urlpatterns = [
    path('dashboard', dashboard , name='dashboard'),
]
