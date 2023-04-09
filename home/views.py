from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login as auth_login, logout
from django.http import HttpResponseRedirect

# Create your views here.

def home(request):
    return render(request , "home/index.html")


def login(request):
    # sourcery skip: hoist-similar-statement-from-if, hoist-statement-from-if, last-if-guard, use-named-expression
    
    if  request.method == 'POST':
        log_email = request.POST.get('log_email')
        log_pass = request.POST.get('log_pass')

        log_user = User.objects.filter(email = log_email)

        if not log_user.exists():
            messages.error(request, "Account not Found.")
            return HttpResponseRedirect(request.path_info)
        
        else:
            log_user = authenticate(email = log_email, password = log_pass)
            

            if log_user:

                auth_login(request, log_user)
                messages.success(request, "Logged in successfully.")
                return redirect('home')

            messages.error(request, "Invalid Credentials, Please try again.")
            return HttpResponseRedirect(request.path_info)
        

    return render(request , "home/login.html")


def register(request):

    if  request.method == 'POST':
        first_name = request.POST.get('fname')
        last_name = request.POST.get('lname')
        username = request.POST.get('username')
        email = request.POST.get('email')
        pass1 = request.POST.get('pass1')
        pass2 = request.POST.get('pass2')
    
        username_check = User.objects.filter(username=username)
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
            myuser = User.objects.create_user(first_name = first_name, last_name = last_name, username = username, email = email, )
            myuser.set_password(pass1)
            myuser.save()
            messages.success(request, "Your account has been created.")
            return redirect('account_activation')

    
    return render(request , "home/register.html")
   

def account_activation(request):
    return render(request , "home/account_activation.html")

    

    
