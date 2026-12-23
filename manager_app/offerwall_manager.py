from django.contrib import messages
from home.models import Profile, Setting
from user_app.models import Offerwall_history
from notifications.models import *
from django.contrib.auth.models import User


def offerwall_payment(username, reward, offerwall_name, other_details, title, message):
    user = User.objects.get(username = username)
    profile = Profile.objects.get( user = user )
    user_offerwall_points = profile.offerwall_points
    amount_number = float(reward)
    update_user_offerwall_points = int(amount_number + user_offerwall_points)

    Profile.objects.filter( user = user ).update(  

            offerwall_points = update_user_offerwall_points,

        )
    
            #Create new Offerwall History
    create_new_offerwall_history = Offerwall_history( 
        username = username,
        offerwall_name = offerwall_name,
        other_details = other_details,
        )
    create_new_offerwall_history.save()

            #Create new Notification
    create_new_notification = Notification( 
        sender = "Admin",
        username = username,
        title = title,
        message = message,
        )
    create_new_notification.save()