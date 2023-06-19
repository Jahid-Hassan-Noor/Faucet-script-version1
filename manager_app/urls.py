from django.urls import path
from manager_app.views import *


urlpatterns = [
    path('manager_dashboard', manager_dashboard , name='manager_dashboard'),
    path('manager_withdrawals', manager_withdrawals , name='manager_withdrawals'),
    path('manager_currencies', manager_currencies , name='manager_currencies'),
    path('manager_faucet', manager_faucet , name='manager_faucet'),
    path('manager_autofaucet', manager_autofaucet , name='manager_autofaucet'),
    path('manager_shortlinks', manager_shortlinks , name='manager_shortlinks'),
    path('manager_rps', manager_rps , name='manager_rps'),
    path('manager_offerwall', manager_offerwall , name='manager_offerwall'),
    path('manager_ptc', manager_ptc , name='manager_ptc'),
    path('manager_ptc_options', manager_ptc_options , name='manager_ptc_options'),
    path('manager_ptc_option_delete/<uid>/', manager_ptc_option_delete , name='manager_ptc_option_delete'),
    path('manager_profile', manager_profile , name='manager_profile'),
    path('manager_settings', manager_settings , name='manager_settings'),
    path('manager_statistics', manager_statistics , name='manager_statistics'),
    path('manager_all_users', manager_all_users , name='manager_all_users'),
    path('manager_banned_users', manager_banned_users , name='manager_banned_users'),
]