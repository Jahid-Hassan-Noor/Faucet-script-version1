from django.urls import path
from manager_app.views import *


urlpatterns = [
    path('manager_dashboard', manager_dashboard , name='manager_dashboard'),
    path('manager_withdrawals', manager_withdrawals , name='manager_withdrawals'),
    path('manager_send_notifications', manager_send_notifications , name='manager_send_notifications'),
    path('manager_withdraw_requests', manager_withdraw_requests , name='manager_withdraw_requests'),
    path('manager_confirm_payment/<uid>/', manager_confirm_payment , name='manager_confirm_payment'),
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
    path('manager_security', manager_security , name='manager_security'),
    path('manager_unblock_ip/<id>/', manager_unblock_ip , name='manager_unblock_ip'),
    path('manager_search_ip', manager_search_ip , name='manager_search_ip'),
    path('manager_block_ip', manager_block_ip , name='manager_block_ip'),
    path('manager_statistics', manager_statistics , name='manager_statistics'),
    path('manager_all_users', manager_all_users , name='manager_all_users'),
    path('manager_search_users', manager_search_users , name='manager_search_users'),
    path('manager_banned_users', manager_banned_users , name='manager_banned_users'),
    path('manager_user_details/<uid>/', manager_user_details , name='manager_user_details'),
    path('manager_delete_user/<id>/', manager_delete_user , name='manager_delete_user'),
    path('manager_ban_user/<uid>/', manager_ban_user , name='manager_ban_user'),
    path('manager_unban_user/<uid>/', manager_unban_user , name='manager_unban_user'),
    path('manager_deposit_user_balance/<uid>/', manager_deposit_user_balance , name='manager_deposit_user_balance'),
    path('manager_delete_currency/<uid>/', manager_delete_currency , name='manager_delete_currency'),
    path('manager_add_currencies', manager_add_currencies , name='manager_add_currencies'),

]