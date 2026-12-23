from django.shortcuts import render, redirect
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from manager_app.models import Blocked_ip, Browser
from django.core.paginator import Paginator
from django.http import HttpResponse
from home.models import Setting

@staff_member_required(login_url='error500')
def manager_security(request):
    all_ips = Blocked_ip.objects.all().order_by('id')
    paginator = Paginator(all_ips, 25)
    page_number = request.GET.get('page')
    ips = paginator.get_page(page_number)

    email_verification_setting = Setting.objects.get( setting_name = "email_verification" )
    email_verification = email_verification_setting.setting_value



    chrome = Browser.objects.get( browser_name = "Google Chrome" )
    firefox = Browser.objects.get( browser_name = "Firefox" )
    brave = Browser.objects.get( browser_name = "Brave" )
    safari = Browser.objects.get( browser_name = "Safari" )
    edge = Browser.objects.get( browser_name = "Microsoft Edge" )



        # Define response headers
    response = HttpResponse()
    response['accept-ch'] = (
        "Sec-Ch-Ua,Sec-Ch-Ua-Full-Version,Sec-Ch-Ua-Platform,Sec-Ch-Ua-Platform-Version,"
        "Sec-Ch-Ua-Arch,Sec-Ch-Bitness,Sec-Ch-Ua-Model,Sec-Ch-Ua-Mobile,Device-Memory,"
        "Dpr,Viewport-Width,Downlink,Ect,Rtt,Save-Data,Sec-Ch-Prefers-Color-Scheme,"
        "Sec-Ch-Prefers-Reduced-Motion,Sec-Ch-Prefers-Contrast,Sec-Ch-Prefers-Reduced-Data,"
        "Sec-Ch-Forced-Colors"
    )
    response['critical-ch'] = (
        "Sec-Ch-Ua,Sec-Ch-Ua-Full-Version,Sec-Ch-Ua-Platform,Sec-Ch-Ua-Platform-Version,"
        "Sec-Ch-Ua-Arch,Sec-Ch-Bitness,Sec-Ch-Ua-Model,Sec-Ch-Ua-Mobile,Device-Memory,"
        "Dpr,Viewport-Width,Downlink,Ect,Rtt,Save-Data,Sec-Ch-Prefers-Color-Scheme,"
        "Sec-Ch-Prefers-Reduced-Motion,Sec-Ch-Prefers-Contrast,Sec-Ch-Prefers-Reduced-Data,"
        "Sec-Ch-Forced-Colors"
    )

    stin = str(request.headers.items())



    context = { 
        'ips': ips,
        'chrome': chrome,
        'firefox': firefox,
        'brave': brave,
        'safari': safari,
        'edge': edge,
        'stin': stin,
        'email_verification': email_verification,
        }
    
    if request.method == 'POST':

        email_verification = request.POST.get('email_verification')

        Setting.objects.filter( setting_name = "email_verification" ).update(
                    setting_value = email_verification
                )
        messages.success(request, "Updated Successfully.")
        return redirect("manager_security")
    
    return render(request , "manager/security.html" , context)


@staff_member_required(login_url='error500')
def manager_block_ip(request):
    if request.method == 'POST':
        ip = request.POST.get('ip')
            #Block the IP Address
        block_ip = Blocked_ip( ip_address = ip )
        block_ip.save()
        messages.success(request, "Blocked Successfully.")
        return redirect("manager_security")
    
    return render(request , "manager/settings.html")


@staff_member_required(login_url='error500')
def manager_unblock_ip(request , id):
    if request.method == 'POST':
        ip = Blocked_ip.objects.get(pk = id)
        ip.delete()
        messages.success(request, "Unblocked Successfully.")
        return redirect("manager_security")

    return redirect("error500")

@staff_member_required(login_url='error500')
def manager_search_ip(request):
    if request.method == 'POST':
        search = request.POST.get('search')
        get_ips = Blocked_ip.objects.filter( ip_address__startswith = search ).order_by('id')
        paginator = Paginator(get_ips, 50)
        page_number = request.GET.get('page')
        ips = paginator.get_page(page_number)
        context = { 
            'ips': ips,
            }
        return render(request , "manager/search_ips.html", context)
    return render(request , "manager/search_ips.html")


@staff_member_required(login_url='error500')
def manager_block_browsers(request):
    if request.method == 'POST':
        chrome_checkbox = request.POST.get('Google Chrome')
        chrome_value = chrome_checkbox == "on"
        firefox_checkbox = request.POST.get('Firefox')
        firefox_value = firefox_checkbox == "on"
        brave_checkbox = request.POST.get('Brave')
        brave_value = brave_checkbox == "on"
        edge_checkbox = request.POST.get('Microsoft Edge')
        edge_value = edge_checkbox == "on"
        safari_checkbox = request.POST.get('Safari')
        safari_value = safari_checkbox == "on"
        
        Browser.objects.filter( browser_name = "Google Chrome" ).update(  
                    is_blocked = chrome_value,
                )

        Browser.objects.filter( browser_name = "Firefox" ).update(  
                    is_blocked = firefox_value,
                )

        Browser.objects.filter( browser_name = "Brave" ).update(  
                    is_blocked = brave_value,
                )

        Browser.objects.filter( browser_name = "Microsoft Edge" ).update(  
                    is_blocked = edge_value,
                )

        Browser.objects.filter( browser_name = "Safari" ).update(  
                    is_blocked = safari_value,
                )
        messages.success(request, "Blocked Successfully !!!")
        return redirect("manager_security")
    return render(request , "manager/security.html")