from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseRedirect, HttpResponse
from home.models import *
from user_app.views.views_common_functions import *

# Create your views here.


                        #  Home View 

def home(request, *args, **kwargs):
    referral_code = str(kwargs.get('referral_code'))

    def get_total_users():
        qs = Profile.objects.all()
        return len(list(qs))

    # Name Settings 
    website_name_get = "website_name"
    website_total_coins_claimed_get = "website_total_coins_claimed"
    website_total_withdrawals_get = "website_total_withdrawals"


    # Getting Settings 
    website_name_setting = Setting.objects.get( setting_name = website_name_get )
    website_total_coins_claimed_setting = Setting.objects.get( setting_name = website_total_coins_claimed_get )
    website_total_withdrawals_setting = Setting.objects.get( setting_name = website_total_withdrawals_get )


    # Converting Settings Value 
    website_name = website_name_setting.setting_value
    website_total_users = convert_userdata_in_MK(get_total_users())
    website_total_coins_claimed = convert_userdata_in_MK(float(website_total_coins_claimed_setting.setting_value))
    website_total_withdrawals = convert_userdata_in_MK(int(website_total_withdrawals_setting.setting_value))


    context = { 
                'website_name': website_name,
                'website_total_users': website_total_users,
                'website_total_coins_claimed': website_total_coins_claimed,
                'website_total_withdrawals': website_total_withdrawals,

               }
    try:
        profile = Profile.objects.get(referral_code = referral_code)
        request.session['ref_profile'] = str(profile.uid)
        print('id', profile.uid)

    except Exception as e:
        pass
    return render(request , "home/index.html", context)



                        # Errors Views 

def error404(request, exception):
    return render(request , "home/error_pages/error404.html")

def error500(request):
    return render(request , "home/error_pages/error500.html")

def error403(request, exception):
    return render(request , "home/error_pages/error403.html")



                        #    Register View 

def register(request):    # sourcery skip: extract-method, low-code-quality
    profile_id = request.session.get('ref_profile')
    print('profile_id', profile_id)
    if request.user.is_authenticated:
        if request.user.is_staff:
            return redirect('manager_dashboard')
        else:
            return redirect('dashboard')
        
    elif request.method == 'POST':
        first_name = request.POST.get('fname')
        last_name = request.POST.get('lname')
        username = request.POST.get('username')
        email = request.POST.get('email')
        pass1 = request.POST.get('pass1')
        pass2 = request.POST.get('pass2')
    
        username_check = User.objects.filter(username = username)
        email_check = User.objects.filter(email=email)


        #Check for errorneous inputs
        if pass1 != pass2 :
            messages.error(request, "Passwords don't match")
            return HttpResponseRedirect(request.path_info)
        
        else:

            if len(pass1) < 8 :
                messages.error(request, "Password must contains at least 8 characters.")
                return HttpResponseRedirect(request.path_info)
            
            if not username.isalnum():
                messages.error(request, "Your username can only contains letters and numbers.")
                return HttpResponseRedirect(request.path_info)
            
            if len(username) > 10:
                messages.error(request, "Your username must be under 10 characters.")
                return HttpResponseRedirect(request.path_info)
            
            if username_check.exists():
                messages.error(request, "This username is already taken.")
                return HttpResponseRedirect(request.path_info)
            
            if email_check.exists():
                messages.error(request, "This email is already taken.")
                return HttpResponseRedirect(request.path_info)

                #Create the User
            newuser = User.objects.create_user(first_name = first_name, last_name = last_name, username = username, email = email )
            newuser.set_password(pass1)
            newuser.save()

                # Referral system 
            if profile_id is not None:
                referred_by_profile = Profile.objects.get(uid = profile_id)
                registered_user = User.objects.get(username = username)
                registered_profile = Profile.objects.get(user = registered_user)
                registered_profile.referred_by = referred_by_profile.user
                registered_profile.save()
            messages.success(request, "Your account has been created. Please go to your email inbox and activate your account.")
            return redirect('home')

    else:
    
        return render(request , "home/register.html")
    



                # Login View 


   
def login(request):
    # sourcery skip: assign-if-exp, extract-duplicate-method, extract-method, hoist-similar-statement-from-if, hoist-statement-from-if, last-if-guard, remove-unnecessary-else, swap-if-else-branches, use-named-expression
    if request.user.is_authenticated:
        if request.user.is_staff:
            return redirect('manager_dashboard')
        else:
            return redirect('dashboard')
        
    elif request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')


        log_user = User.objects.filter(username = username)
        
        # Check for errorneous inputs

        if not log_user.exists():
            messages.error(request, "Account not Found.")
            return HttpResponseRedirect(request.path_info)
        
        if not log_user[0].profile.is_email_verified:
            messages.warning(request, "Your account is not verified.")
            return HttpResponseRedirect(request.path_info)

        log_user = authenticate(request, username = username, password = password)

        if log_user is not None:
            if log_user.is_staff:
                auth_login(request, log_user)
                messages.success(request, "Logged in successfully, Admin.")
                return redirect('manager_dashboard')

            else:
                auth_login(request, log_user)
                messages.success(request, "Logged in successfully.")
                return redirect('dashboard')

        else:
            messages.error(request, "Invalid Credentials, Please try again.")
            return HttpResponseRedirect(request.path_info)
        
    else:
        return render(request , "home/login.html")
    



            #   Activate Email View 


    
def activate_email(request , email_token):
    try:
        user = Profile.objects.get(email_token = email_token)
        referred_by = user.referred_by
        user.is_email_verified = True
        user.save()
        referrer_profile = getting_referrer_profile_function(referred_by)
        referrer_uid = getting_referrer_uid_function(referred_by)
        referrer_exp = getting_referrer_exp_function(referred_by)
        updated_referrer_exp = referrer_exp + 10
        if referrer_profile is not None:
            Profile.objects.filter( uid = referrer_uid ).update(
                exp = updated_referrer_exp
            )
        return redirect('/')
    except Exception as e:
        return HttpResponse("Invalid token")
    


            # Logout View 
            
@login_required(login_url='login')
def logout(request):
    auth_logout(request)
    messages.success(request, "Logged out successfully.")
    return redirect('home')


