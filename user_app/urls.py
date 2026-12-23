from django.urls import path
from user_app.views import *


urlpatterns = [
    # Dashboard
    path('dashboard', dashboard , name='dashboard'),
    # Withdrawals
    path('withdraw', withdraw , name='withdraw'),
    path('withdraw_request/<str:key>/', withdraw_request , name='withdraw_request'),
    # Deposit 
    path('deposit', deposit , name='deposit'),
    path('deposit_callback', deposit_callback , name='deposit_callback'),
    path('deposit_failed', deposit_failed , name='deposit_failed'),
    path('deposit_successfull', deposit_successfull , name='deposit_successfull'),
    # Refferals
    path('referrals', referrals , name='referrals'),
    # Revenue Share
    path('revenue_share', revenue_share , name='revenue_share'),
    path('buy_shares', buy_shares , name='buy_shares'),
    path('convert_coupons', convert_coupons , name='convert_coupons'),
    # Daily Bonus
    path('daily_bonus', daily_bonus , name='daily_bonus'),
    # Faucet
    path('faucet', faucet , name='faucet'),
    # Shortlinks
    path('shortlinks', shortlinks , name='shortlinks'),
    path('shortlink_claim_page', shortlink_claim_page , name='shortlink_claim_page'),
    path('shortlink_end_page/<uid>/', shortlink_end_page , name='shortlink_end_page'),
    # RPS
    path('rps', rps , name='rps'),
    # Offerwall 
    path('offerwall', offerwall , name='offerwall'),
    path('offerwall_points_to_tokens', offerwall_points_to_tokens , name='offerwall_points_to_tokens'),
    path('offerwall_excentiv', offerwall_excentiv , name='offerwall_excentiv'),
    path('offerwall_kiddywall', offerwall_kiddywall , name='offerwall_kiddywall'),
    path('offerwall_timewall', offerwall_timewall , name='offerwall_timewall'),
    path('offerwall_cpx', offerwall_cpx , name='offerwall_cpx'),
    path('offerwall_iframe_page/<str:offerwall_name>/', offerwall_iframe_page , name='offerwall_iframe_page'),
    # PTC 
    path('ptc_iframe', ptc_iframe , name='ptc_iframe'),
    path('ptc_iframe_ads_page/<uid>/', ptc_iframe_ads_page , name='ptc_iframe_ads_page'),
    path('ptc_iframe_claim_page', ptc_iframe_claim_page , name='ptc_iframe_claim_page'),
    path('ptc_window', ptc_window , name='ptc_window'),
    path('ptc_window_ads_page/<uid>/', ptc_window_ads_page , name='ptc_window_ads_page'),
    path('ptc_window_claim_page', ptc_window_claim_page , name='ptc_window_claim_page'),
    path('extraptc', extraptc , name='extraptc'),
    path('exofferwallme', exofferwallme , name='exofferwallme'),
    path('bitcotasks_callback', bitcotasks_callback , name='bitcotasks_callback'),
    # Micro Tasks
    path('micro_tasks', micro_tasks , name='micro_tasks'),
    path('micro_task_details/<uid>/', micro_task_details , name='micro_task_details'),
    path('submit_micro_task', submit_micro_task , name='submit_micro_task'),
    # Lottery 
    path('lottery', lottery , name='lottery'),
    path('lottery_tickets', lottery_tickets , name='lottery_tickets'),
    # Create Ads
    path('createads', createads , name='createads'),
    path('manageads', manageads , name='manageads'),
    path('delete_ptc_ads/<uid>/', delete_ptc_ads , name='delete_ptc_ads'),
    # Create Tasks
    path('create_tasks', create_tasks , name='create_tasks'),
    path('manage_tasks', manage_tasks , name='manage_tasks'),
    path('delete_task/<uid>/', delete_task , name='delete_task'),
    path('edit_task/<uid>/', edit_task , name='edit_task'),
    path('task_submissions/<uid>/', task_submissions , name='task_submissions'),
    path('submission_details/<uid>/', submission_details , name='submission_details'),
    path('approve_submission/<user_uid>/<sb_uid>/', approve_submission , name='approve_submission'),
    path('reject_submission/<user_uid>/<sb_uid>/', reject_submission , name='reject_submission'),
    # Settings 
    path('settings', settings , name='settings'),
    path('update_faucetpay_email', update_faucetpay_email , name='update_faucetpay_email'),
    path('update_cwallet_id', update_cwallet_id , name='update_cwallet_id'),
    path('verify_email', verify_email , name='verify_email'),
    # Profile 
    path('profile', profile , name='profile'),
    # Transfer 
    path('transfer', transfer , name='transfer'),
    # History 
    path('history', history , name='history'),
    # Notifications 
    path('notifications', notifications , name='notifications'),
    path('view_notification/<uid>/', view_notification , name='view_notification'),
    path('delete_notification/<uid>/', delete_notification , name='delete_notification'),
]
