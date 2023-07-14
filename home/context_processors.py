from home.models import *
from notifications.models import *
from manager_app.models import *
from user_app.views.views_common_functions import *
from django.db.models import Q

def website_details(request):

    users = Profile.objects.all()
    total_users = len(list(users))
    withdrawals = Withdrawal.objects.all()
    total_withdrawals = len(list(withdrawals))
    notifications = 0
    manager_notifications = 0

    try:
        profile = Profile.objects.get(user = request.user)
        username = profile.user
        notifications_list = Notification.objects.filter( Q(username = username) & Q(is_seen = False) )
        notifications = len(list(notifications_list))
        if notifications > 9:
            notifications = "9+"

    except Exception as e:
        pass

    try:
        manager_notifications_list = Payment_request.objects.all()
        manager_notifications = len(list(manager_notifications_list))
        if manager_notifications > 9:
            manager_notifications = "9+"

    except Exception as e:
        pass


    # Getting Settings 
    website_name_setting = Setting.objects.get( setting_name = "website_name" )
    website_description_setting = Setting.objects.get( setting_name = "website_description" )
    website_total_coins_claimed_setting = Setting.objects.get( setting_name = "website_total_coins_claimed" )
    website_total_withdrawals_setting = Setting.objects.get( setting_name = "website_total_withdrawals" )

    # Converting Settings Value 
    website_name = website_name_setting.setting_value
    website_description = website_description_setting.setting_value
    website_total_users = convert_userdata_in_MK(total_users)
    website_total_coins_claimed = convert_userdata_in_MK(float(website_total_coins_claimed_setting.setting_value))
    website_total_withdrawals = convert_userdata_in_MK(int(website_total_withdrawals_setting.setting_value))

    return { 
            'website_name' : website_name,
            'website_description' : website_description,
            'website_total_users': website_total_users,
            'total_withdrawals': total_withdrawals,
            'website_total_coins_claimed': website_total_coins_claimed,
            'website_total_withdrawals': website_total_withdrawals,
            'notifications_count': notifications,
            'manager_notifications_count': manager_notifications,
        }