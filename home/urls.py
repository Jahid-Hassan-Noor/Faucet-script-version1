from django.urls import path
from home.views import *

urlpatterns = [
    path('', home , name='home'),
    path('login', login , name='login'),
    path('register', register , name='register'),
    path('account_activation', account_activation , name='account_activation')
]
