from home.models import *
from user_app.views.views_common_functions import *

def website_details(request):

    def get_total_users():
        qs = Profile.objects.all()
        return len(list(qs))


    # Getting Settings 
    website_name_setting = Setting.objects.get( setting_name = "website_name" )
    website_description_setting = Setting.objects.get( setting_name = "website_description" )
    website_total_coins_claimed_setting = Setting.objects.get( setting_name = "website_total_coins_claimed" )
    website_total_withdrawals_setting = Setting.objects.get( setting_name = "website_total_withdrawals" )

    # Converting Settings Value 
    website_name = website_name_setting.setting_value
    website_description = website_description_setting.setting_value
    website_total_users = convert_userdata_in_MK(get_total_users())
    website_total_coins_claimed = convert_userdata_in_MK(float(website_total_coins_claimed_setting.setting_value))
    website_total_withdrawals = convert_userdata_in_MK(int(website_total_withdrawals_setting.setting_value))

    return { 
            'website_name' : website_name,
            'website_description' : website_description,
            'website_total_users': website_total_users,
            'website_total_coins_claimed': website_total_coins_claimed,
            'website_total_withdrawals': website_total_withdrawals,
        }