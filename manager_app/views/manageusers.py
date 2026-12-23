from django.shortcuts import render, redirect
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.http import JsonResponse
from home.models import Profile, Withdrawal
from django.contrib.auth.models import User
from user_app.models import *
from user_app.views.views_common_functions import convert_userdata_in_MK
from django.core.paginator import Paginator


@staff_member_required(login_url='error500')
def manager_all_users(request):
    all_users = User.objects.all().order_by('id')
    paginator = Paginator(all_users, 50)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    context = { 
            'users': page_obj,
            }
    
    return render(request , "manager/all_users.html" ,  context)

# User search API 
@staff_member_required(login_url='error500')
def manager_search_users(request):
    if request.method == 'POST':
        search = request.POST.get('search')
        get_users = User.objects.filter( username__startswith = search )

        context = { 
            'payload': get_users,
            }
        return render(request , "manager/search_users.html", context)
    return render(request , "manager/search_users.html")


@staff_member_required(login_url='error500')
def manager_banned_users(request):
    all_users = Profile.objects.filter( is_account_banned = True ).order_by('uid')
    paginator = Paginator(all_users, 50)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    context = { 
            'users': page_obj,
            }
    
    return render(request , "manager/banned_users.html", context)

@staff_member_required(login_url='error500')
def manager_user_details(request, user):
    userx = User.objects.get(username = user)
    user = Profile.objects.get(user = userx)
    uid = user.uid
    # uid = userx.
    username = userx.username


    # Getting User data from database
    user_referrals = user.get_referred_porfiles()
    paginator = Paginator(user_referrals, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    get_user_balance = user.balance
    get_user_advertiser_balance = user.advertiser_balance
    get_user_energy = user.energy
    level = user.level
    exp = user.exp
    total_deposit = user.total_deposit


    # Converting data in Million, Kilo
    balance = convert_userdata_in_MK(get_user_balance)
    advertiser_balance = convert_userdata_in_MK(get_user_advertiser_balance)
    energy = convert_userdata_in_MK(get_user_energy)

    
    # Getting user statistics
    faucet = len(list(Faucet_history.objects.filter( user_uid = uid )))
    shortlinks = len(list(Shortlink_history.objects.filter( user_uid = uid )))
    offerwall = len(list(Offerwall_history.objects.filter( username = username )))
    ptc = len(list(Ptc_history.objects.filter( user_uid = uid )))
    rps = len(list(Rps_history.objects.filter( user_uid = uid )))
    withdrawals = Withdrawal.objects.filter( username = username ).order_by('withdraw_time')

    # Sending user data by context  
    context = { 
                'user': user,
                'referrals': page_obj,
                'balance' : balance,
                'advertiser_balance' : advertiser_balance,
                'energy' : energy,
                'level' : level,
                'exp' : exp,
                'total_deposit' : total_deposit,
                'faucet_claims' : faucet,
                'shortlinks_claims' : shortlinks,
                'offerwall_claims' : offerwall,
                'ptc_claims' : ptc,
                'rps_claims' : rps,
                'withdrawals' : withdrawals,
               }
    
    return render(request , "manager/user_details.html", context)

@staff_member_required(login_url='error500')
def manager_delete_user(request, id):
    if request.method == 'POST':
        user = User.objects.get(pk = id)
        user.delete()
        messages.success(request, "Deleted Successfully.")
        return redirect("manager_all_users")
    return redirect("error500")

@staff_member_required(login_url='error500')
def manager_ban_user(request, uid):
    if request.method == 'POST':
        user = Profile.objects.get(pk = uid)
        user.is_account_banned = True
        user.save()
        return_message = "User Banned Successfully."
        icon_type = "success"
        message_type = "Successful"
        return JsonResponse({"return_message": return_message, "message_type": message_type, "icon_type": icon_type,})
    return redirect("error500")

@staff_member_required(login_url='error500')
def manager_unban_user(request, uid):
    if request.method == 'POST':
        user = Profile.objects.get(pk = uid)
        user.is_account_banned = False
        user.save()
        return_message = "User Unbanned Successfully."
        icon_type = "success"
        message_type = "Successful"
        return JsonResponse({"return_message": return_message, "message_type": message_type, "icon_type": icon_type,})
    return redirect("error500")

@staff_member_required(login_url='error500')
def manager_deposit_user_balance(request, uid):
    if request.method == 'POST':
        user = Profile.objects.get(pk = uid)
        amount = request.POST.get('amount')
        user.balance = user.balance + int(amount)
        user.save()
        return_message = f"{amount} tokens deposited Successfully."
        icon_type = "success"
        message_type = "Successful"
        return JsonResponse({"return_message": return_message, "message_type": message_type, "icon_type": icon_type,})
    return redirect("error500")




@staff_member_required(login_url='error500')
def manager_ban_all_referrals(request, uid):
    user = Profile.objects.get(pk = uid)
    user_uid = user.uid
    user_referrals = user.get_referred_porfiles()
    if user_referrals is not None:
        for u in user_referrals:
            u.is_account_banned = True
            u.save()
        messages.success(request, "All Referred Users Banned Successfully.")
    return redirect("manager_user_details", user_uid)




@staff_member_required(login_url='error500')
def manager_delete_all_referrals(request, uid):
    user = Profile.objects.get(pk = uid)
    username = user.user.username
    user_referrals = user.get_referred_porfiles()
    if user_referrals is not None:
        for u in user_referrals:
            username = u.user
            user = User.objects.get(username = username)
            user.delete()
        messages.success(request, "All Referred Users Deleted Successfully.")
    return redirect("manager_user_details", username)