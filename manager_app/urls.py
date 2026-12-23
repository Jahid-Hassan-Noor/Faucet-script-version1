from django.urls import path
from manager_app.views import *


urlpatterns = [
    # Dashboard
    path('manager_dashboard', manager_dashboard , name='manager_dashboard'),
    # Settings 
    path('manager_settings', manager_settings , name='manager_settings'),
    path('manager_update_website_settings', manager_update_website_settings , name='manager_update_website_settings'),
    path('manager_update_website_details', manager_update_website_details , name='manager_update_website_details'),
    path('manager_update_apis', manager_update_apis , name='manager_update_apis'),
    path('manager_adcodes', manager_adcodes , name='manager_adcodes'),
    path('manager_update_horizontal_adcodes', manager_update_horizontal_adcodes , name='manager_update_horizontal_adcodes'),
    path('manager_update_vertical_adcodes', manager_update_vertical_adcodes , name='manager_update_vertical_adcodes'),
    # Security
    path('manager_security', manager_security , name='manager_security'),
    path('manager_unblock_ip/<id>/', manager_unblock_ip , name='manager_unblock_ip'),
    path('manager_search_ip', manager_search_ip , name='manager_search_ip'),
    path('manager_block_browsers', manager_block_browsers , name='manager_block_browsers'),
    path('manager_block_ip', manager_block_ip , name='manager_block_ip'),
    # Currencies
    path('manager_currencies', manager_currencies , name='manager_currencies'),
    path('manager_add_currencies', manager_add_currencies , name='manager_add_currencies'),
    path('manager_delete_currencies/<uid>/', manager_delete_currencies , name='manager_delete_currencies'),
    path('manager_update_currencies/<uid>/', manager_update_currencies , name='manager_update_currencies'),
    path('manager_refresh_currencies', manager_refresh_currencies , name='manager_refresh_currencies'),
    # Statistics
    path('manager_statistics', manager_statistics , name='manager_statistics'),
    # Users 
    path('manager_all_users', manager_all_users , name='manager_all_users'),
    path('manager_search_users', manager_search_users , name='manager_search_users'),
    path('manager_banned_users', manager_banned_users , name='manager_banned_users'),
    path('manager_user_details/<user>/', manager_user_details , name='manager_user_details'),
    path('manager_delete_user/<id>/', manager_delete_user , name='manager_delete_user'),
    path('manager_ban_user/<uid>/', manager_ban_user , name='manager_ban_user'),
    path('manager_ban_all_referrals/<uid>/', manager_ban_all_referrals , name='manager_ban_all_referrals'),
    path('manager_delete_all_referrals/<uid>/', manager_delete_all_referrals , name='manager_delete_all_referrals'),
    path('manager_unban_user/<uid>/', manager_unban_user , name='manager_unban_user'),
    path('manager_deposit_user_balance/<uid>/', manager_deposit_user_balance , name='manager_deposit_user_balance'),
    # Notificaitons
    path('manager_send_notifications', manager_send_notifications , name='manager_send_notifications'),
    # Withdrawals
    path('manager_withdrawals', manager_withdrawals , name='manager_withdrawals'),
    path('manager_withdraw_requests', manager_withdraw_requests , name='manager_withdraw_requests'),
    path('manager_confirm_payment/<uid>/', manager_confirm_payment , name='manager_confirm_payment'),
    # Manage ads 
    path('manager_manage_ads', manager_manage_ads , name='manager_manage_ads'),
    path('manager_pending_ads', manager_pending_ads , name='manager_pending_ads'),
    path('manager_approve_ptc_ads/<uid>/', manager_approve_ptc_ads , name='manager_approve_ptc_ads'),
    path('manager_delete_ptc_ads/<uid>/', manager_delete_ptc_ads , name='manager_delete_ptc_ads'),
    path('manager_delete_pending_ptc_ads/<uid>/', manager_delete_pending_ptc_ads , name='manager_delete_pending_ptc_ads'),
    # Manage ads 
    path('manager_manage_tasks', manager_manage_tasks , name='manager_manage_tasks'),
    path('manager_pending_tasks', manager_pending_tasks , name='manager_pending_tasks'),
    path('manager_approve_task/<uid>/', manager_approve_task , name='manager_approve_task'),
    path('manager_delete_task/<uid>/', manager_delete_task , name='manager_delete_task'),
    path('manager_delete_pending_task/<uid>/', manager_delete_pending_task , name='manager_delete_pending_task'),
    # Revenue Share
    path('manager_revenue_share', manager_revenue_share , name='manager_revenue_share'),
    path('manager_revenue_share_settings', manager_revenue_share_settings , name='manager_revenue_share_settings'),
    # Daily Bonus
    path('manager_daily_bonus', manager_daily_bonus , name='manager_daily_bonus'),
    path('manager_daily_bouns_settings', manager_daily_bouns_settings , name='manager_daily_bouns_settings'),
    # Faucet
    path('manager_faucet', manager_faucet , name='manager_faucet'),
    path('manager_update_faucet_settings', manager_update_faucet_settings , name='manager_update_faucet_settings'),
    # Shortlinks
    path('manager_shortlinks', manager_shortlinks , name='manager_shortlinks'),
    path('manager_create_shortlink', manager_create_shortlink , name='manager_create_shortlink'),
    path('manager_delete_shortlink/<uid>/', manager_delete_shortlink , name='manager_delete_shortlink'),
    # RPS
    path('manager_rps', manager_rps , name='manager_rps'),
    path('manager_rps_settings', manager_rps_settings , name='manager_rps_settings'),
    # Offerwall 
    path('manager_offerwall', manager_offerwall , name='manager_offerwall'),
    path('manager_pending_offerwall_details/<uid>/', manager_pending_offerwall_details , name='manager_pending_offerwall_details'),
    path('manager_confirm_pending_offerwall/<uid>/', manager_confirm_pending_offerwall , name='manager_confirm_pending_offerwall'),
    path('manager_delete_pending_offerwall/<uid>/', manager_delete_pending_offerwall , name='manager_delete_pending_offerwall'),
    path('manager_manage_offerwalls', manager_manage_offerwalls , name='manager_manage_offerwalls'),
    # PTC 
    path('manager_ptc', manager_ptc , name='manager_ptc'),
    path('manager_ptc_options', manager_ptc_options , name='manager_ptc_options'),
    path('manager_ptc_option_delete/<str:ad_type>/<uid>/', manager_ptc_option_delete , name='manager_ptc_option_delete'),
    path('manager_extraptc_update_settings', manager_extraptc_update_settings , name='manager_extraptc_update_settings'),
    # Micro Tasks
    path('manager_mtasks', manager_mtasks , name='manager_mtasks'),
    path('manager_mtasks_options', manager_mtasks_options , name='manager_mtasks_options'),
    path('manager_mtasks_option_delete/<uid>/', manager_mtasks_option_delete , name='manager_mtasks_option_delete'),
    # Lottery 
    path('manager_lottery', manager_lottery , name='manager_lottery'),
    path('manager_draw_lottery', manager_draw_lottery , name='manager_draw_lottery'),
    path('manager_start_lottery', manager_start_lottery , name='manager_start_lottery'),
    # Profile
    path('manager_profile', manager_profile , name='manager_profile'),

]