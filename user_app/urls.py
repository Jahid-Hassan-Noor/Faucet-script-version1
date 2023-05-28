from django.urls import path
from user_app.views import *


urlpatterns = [
    path('dashboard', dashboard , name='dashboard'),
    path('withdraw', withdraw , name='withdraw'),
    path('faucet', faucet , name='faucet'),
    path('autofaucet', autofaucet , name='autofaucet'),
    path('shortlinks', shortlinks , name='shortlinks'),
    path('rps', rps , name='rps'),
    path('offerwall', offerwall , name='offerwall'),
    path('ptc', ptc , name='ptc'),
    path('createads', createads , name='createads'),
    path('manageads', manageads , name='manageads'),
    path('profile', profile , name='profile'),
    path('deposit', deposit , name='deposit'),
    path('settings', settings , name='settings'),
    path('history', history , name='history'),
]
