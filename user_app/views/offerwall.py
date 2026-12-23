from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseRedirect, HttpResponse
from home.models import Profile, Setting
from manager_app.models import Feature, Offerwall, Pending_offerwall
from notifications.models import *
from hashlib import md5, sha256
from django.db.models import Q
from django.views.decorators.csrf import csrf_exempt
from django.db import transaction
from django.db.models import F, FloatField
from django.db.models.functions import Cast
from decimal import Decimal, InvalidOperation
import math



@login_required(login_url='login')
def offerwall(request):


        # Getting Settings 
    available_offerwalls = Offerwall.objects.filter( Q(is_on = True) & ~Q(offerwall_name = "cpx"))
    feature_offerwall = Feature.objects.get( feature_name = "offerwall" )
    offerwall_points_to_tokens_setting = Setting.objects.get( setting_name = "offerwall_points_to_tokens" )

    profile = Profile.objects.get(user = request.user)
    username = profile.user.username
    email = profile.user.email

    cpx = Offerwall.objects.get(offerwall_name = "cpx")
    cpx_security_hash = cpx.offerwall_secret_key
    cpx_app_id = cpx.offerwall_public_key
    cpx_secure_hash = md5(f"{username}-{cpx_security_hash}".encode()).hexdigest()

        # Converting Settings Value 
    offerwall_points_to_tokens = float(offerwall_points_to_tokens_setting.setting_value)
    context = { 
                'feature_offerwall': feature_offerwall,
                'available_offerwalls': available_offerwalls,
                'offerwall_points_to_tokens': offerwall_points_to_tokens,
                'cpx': cpx,
                'cpx_secure_hash': cpx_secure_hash,
                'cpx_app_id': cpx_app_id,
                'username': username,
                'email': email,
               }
    return render(request , "user/offerwall.html", context )





        # Offerwall iframe page view 

@login_required(login_url='login')
def offerwall_iframe_page(request , offerwall_name):

    user = Profile.objects.get(user = request.user)
    username = user.user

    feature_offerwall = Feature.objects.get( feature_name = "offerwall" )


    offerwall = Offerwall.objects.get(offerwall_name = offerwall_name)

    context = { 
            'feature_offerwall': feature_offerwall,
            'offerwall': offerwall,
            'username': username,
            'offerwall_name': offerwall_name,
            }
    return render(request , "user/offerwall_iframe_page.html", context )





        # Convert Offerwall Points to Tokens page view 



@login_required(login_url='login')
def offerwall_points_to_tokens(request):

    if request.method == 'POST':
        amount = request.POST.get('offerwall_points_amount')

        try:
            amount_points = Decimal(amount)
        except (InvalidOperation, TypeError, ValueError):
            messages.warning(request, "Enter a valid positive whole number of offerwall points.")
            return HttpResponseRedirect(request.path_info)

        if not amount_points.is_finite() or amount_points <= 0 or amount_points != amount_points.to_integral_value():
            messages.warning(request, "Enter a valid positive whole number of offerwall points.")
            return HttpResponseRedirect(request.path_info)

        amount_int = int(amount_points)
        profile = Profile.objects.get(user = request.user)
        if amount_int > (profile.offerwall_points or 0):
            messages.warning(request, "You don't have enough offerwall points.")
            return HttpResponseRedirect(request.path_info)

            # Getting Settings 
        offerwall_points_to_tokens_setting = Setting.objects.get( setting_name = "offerwall_points_to_tokens" )
        website_total_tokens_claimed_setting = Setting.objects.get( setting_name = "website_total_tokens_claimed" )

            # Converting Settings Value 
        offerwall_points_to_tokens = float(offerwall_points_to_tokens_setting.setting_value)
        amount_of_tokens = amount_int * offerwall_points_to_tokens

        with transaction.atomic():
            updated = Profile.objects.filter(
                uid = profile.uid,
                offerwall_points__gte = amount_int,
            ).update(
                offerwall_points = F('offerwall_points') - amount_int,
                balance = F('balance') + amount_of_tokens,
            )
            if updated:
                Setting.objects.filter(setting_name = "website_total_tokens_claimed").update(
                    setting_value = Cast(F('setting_value'), FloatField()) + amount_of_tokens
                )

        if updated:
            messages.success(request, f"{amount_of_tokens} tokens have been added to your balance.")
        else:
            messages.warning(request, "You don't have enough offerwall points.")
        return HttpResponseRedirect(request.path_info)

    return redirect("offerwall")




# Excentiv 

@csrf_exempt
def offerwall_excentiv(request):

    username = request.GET.get("userid")
    status = request.GET.get("status")
    transactionid = request.GET.get("transactionid")
    reward = request.GET.get("reward")
    payout = request.GET.get("payout")
    secret = request.GET.get("secret")


    offerwall = Offerwall.objects.get( offerwall_name = "excentiv" )
    secret_key = offerwall.offerwall_secret_key

    signature = md5((username + transactionid + str(reward) + secret_key).encode()).hexdigest()


    if (status == 1) | (status == "1"):

        if secret == signature:

            amount_number = float(reward)

            title = "Congratulations !!!"
            message = f"Offerwall claimed successfully(Excentive). {reward} Offerwall Points have been added to your account."

                            #Create new Pending Offerwall
            create_new_pending_offerwall = Pending_offerwall( 
                username = username,
                offerwall_points = amount_number,
                title = title,
                message = message,
                offerwall_name = "Excentiv",
                other_details = f"Offerwall - Excentive, User Reward - {reward}, Amount in USD - {payout}$, Transaction ID - {transactionid}",
                )
            create_new_pending_offerwall.save()

        else:

            title = "Sorry !!!"
            message = "Offerwall claim was unsuccessful. Try again later."


                #Create new notification
            create_new_notification = Notification( 
                sender = "Admin",
                username = username,
                title = title,
                message = message,
                )
            create_new_notification.save()
        
    return HttpResponse("Done! Task completed")



# Kiddywall

@csrf_exempt
def offerwall_kiddywall(request):

    username = request.GET.get("userid")
    status = request.GET.get("status")
    transactionid = request.GET.get("transactionid")
    reward = request.GET.get("reward")
    payout = request.GET.get("payout")
    secret = request.GET.get("secret")


    offerwall = Offerwall.objects.get( offerwall_name = "kiddywall" )
    secret_key = offerwall.offerwall_secret_key

    signature = md5((username + transactionid + str(reward) + secret_key).encode()).hexdigest()


    if (status == 1) | (status == "1"):

        if secret == signature:
  
            amount_number = float(reward)

            title = "Congratulations !!!"
            message = f"Offerwall claimed successfully(Kiddywall). {reward} Offerwall Points have been added to your account."

                            #Create new Pending Offerwall
            create_new_pending_offerwall = Pending_offerwall( 
                username = username,
                offerwall_points = amount_number,
                title = title,
                message = message,
                offerwall_name = "Kiddywall",
                other_details = f"Offerwall - Kiddywall, User Reward - {reward}, Amount in USD - {payout}$, Transaction ID - {transactionid}",
                )
            create_new_pending_offerwall.save()

        else:

            title = "Sorry !!!"
            message = "Offerwall claim was unsuccessful. Try again later."

                #Create new notification
            create_new_notification = Notification( 
                sender = "Admin",
                username = username,
                title = title,
                message = message,
                )
            create_new_notification.save()
        
    return HttpResponse("Done! Task completed")





# Timewall


@csrf_exempt
def offerwall_timewall(request):

    username = request.GET.get("userid")
    type = request.GET.get("type")
    transactionid = request.GET.get("transactionid")
    reward = request.GET.get("reward")
    revenue = request.GET.get("revenue")
    hash = request.GET.get("hash")
    userip = request.GET.get("userip")


    offerwall = Offerwall.objects.get( offerwall_name = "timewall" )
    secret_key = offerwall.offerwall_secret_key

    signature = sha256((username + str(revenue) + secret_key).encode()).hexdigest()


    if hash == signature:
        try:
            reward_amount = abs(float(reward))
        except (TypeError, ValueError):
            return HttpResponse("Invalid reward", status=400)
        if not math.isfinite(reward_amount) or reward_amount == 0:
            return HttpResponse("Invalid reward", status=400)

        amount_number = reward_amount if type == "credit" else -reward_amount

        if type == "credit":
            title = "Congratulations !!!"
            message = f"Offerwall claimed successfully(Timewall). {reward_amount} Offerwall Points have been added to your account."
        else:
            title = "Rejected !!!"
            message = f"Offerwall claim unsuccessful(Timewall). {reward_amount} Offerwall Points have been deducted from your account."

                        #Create new Offerwall History
        create_new_pending_offerwall = Pending_offerwall( 
            username = username,
            offerwall_points = amount_number,
            title = title,
            message = message,
            offerwall_name = "Timewall",
            other_details = f"Offerwall - Timewall, User Reward - {reward_amount}, Amount in USD - {revenue}$, Transaction ID - {transactionid}, User IP Address - {userip}.",
            )
        create_new_pending_offerwall.save()

    else:

        title = "Sorry !!!"
        message = "Offerwall claim was unsuccessful. Try again later."


            #Create new notification
        create_new_notification = Notification( 
            sender = "Admin",
            username = username,
            title = title,
            message = message,
            )
        create_new_notification.save()
        
    return HttpResponse("Done! Task completed")







# CPX Research


@csrf_exempt
def offerwall_cpx(request):

    username = request.GET.get("userid")
    status = request.GET.get("status")
    transactionid = request.GET.get("transactionid")
    reward = request.GET.get("reward")
    amount_usd = request.GET.get("amount_usd")
    hash = request.GET.get("hash")
    userip = request.GET.get("userip")
    offer_id = request.GET.get("offer_id")


    offerwall = Offerwall.objects.get( offerwall_name = "cpx" )
    secret_key = offerwall.offerwall_secret_key

    signature = md5(f"{transactionid}-{secret_key}".encode()).hexdigest()


    if hash == signature:

        if (status == 1) | (status == "1"):
            title = "Congratulations !!!"
            message = f"Offerwall claimed successfully(CPX Research). {reward} Offerwall Points have been added to your account."
            
        else:
            reward = 0
            title = "Rejected !!!"
            message = f"Offerwall claim unsuccessful(CPX Research). {reward} Offerwall Points have been deducted from your account."
        
        amount_number = float(reward)

                        #Create new Offerwall History
        create_new_pending_offerwall = Pending_offerwall( 
            username = username,
            offerwall_points = amount_number,
            title = title,
            message = message,
            offerwall_name = "CPX Research",
            other_details = f"Offerwall - CPX Research, User Reward - {reward}, Amount in USD - {amount_usd}$, Transaction ID - {transactionid}, User IP Address - {userip}. Offerwall ID - {offer_id}.",
            )
        create_new_pending_offerwall.save()

    else:

        title = "Sorry !!!"
        message = "Offerwall claim was unsuccessful. Try again later."


            #Create new notification
        create_new_notification = Notification( 
            sender = "Admin",
            username = username,
            title = title,
            message = message,
            )
        create_new_notification.save()
        
    return HttpResponse("Done! Task completed")





# https://yourdomain.com/postback.php?userid={{userId}}&transactionid={{transactionId}}&reward={{rewardValue}}&payout={{payout}}&userip={{userIp}}&status={{status}}&secret={{secret}}
# http://127.0.0.1:8000/user/offerwall_timewall?userid={userID}&reward={currencyAmount}&userip={ip}&transactionid={transactionID}&revenue={revenue}&type={type}&hash={hash}
# https://claimcrypto.cc/user/offerwall_cpx?status={status}&transactionid={trans_id}&userid={user_id}&reward={amount_local}&amount_usd={amount_usd}&offer_id={offer_ID}&hash={secure_hash}&userip={ip_click}