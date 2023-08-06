from django.urls import path
from user_app.views import *


urlpatterns = [
    path('dashboard', dashboard , name='dashboard'),
    path('convert', convert , name='convert'),
    path('coin_swap', coin_swap , name='coin_swap'),
    path('withdraw_page1', withdraw_page1 , name='withdraw_page1'),
    path('withdraw_page2/<str:key>/', withdraw_page2 , name='withdraw_page2'),
    path('withdraw_request', withdraw_request , name='withdraw_request'),
    path('faucet', faucet , name='faucet'),
    path('faucet_claim/<str:key>/', faucet_claim , name='faucet_claim'),
    path('autofaucet', autofaucet , name='autofaucet'),
    path('shortlinks', shortlinks , name='shortlinks'),
    path('shortlink_claim_page', shortlink_claim_page , name='shortlink_claim_page'),
    path('shortlink_end_page/<uid>/', shortlink_end_page , name='shortlink_end_page'),
    path('rps', rps , name='rps'),
    path('offerwall', offerwall , name='offerwall'),
    path('ptc', ptc , name='ptc'),
    path('ptc_ads_page/<uid>/', ptc_ads_page , name='ptc_ads_page'),
    path('ptc_claim_page', ptc_claim_page , name='ptc_claim_page'),
    path('createads', createads , name='createads'),
    path('manageads', manageads , name='manageads'),
    path('delete_ptc_ads/<uid>/', delete_ptc_ads , name='delete_ptc_ads'),
    path('profile', profile , name='profile'),
    path('deposit', deposit , name='deposit'),
    path('settings', settings , name='settings'),
    path('update_faucetpay_email', update_faucetpay_email , name='update_faucetpay_email'),
    path('history', history , name='history'),
    path('notifications', notifications , name='notifications'),
    path('view_notification/<uid>/', view_notification , name='view_notification'),
    path('delete_notification/<uid>/', delete_notification , name='delete_notification'),
]
