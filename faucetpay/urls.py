from django.urls import path
# from FaucetPay.views import faucetpay_payment
from faucetpay.views import *


urlpatterns = [
    path('faucetpay_payment', faucetpay_payment , name='faucetpay_payment'),
    path('delete_currency/<id>/', delete_currency , name='delete_currency'),
    path('add_currencies', add_currencies , name='add_currencies'),
]