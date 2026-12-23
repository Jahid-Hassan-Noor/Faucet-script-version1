from django.http import HttpResponse
from manager_app.models import Browser


def browser_check(request):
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

    # Getting Blocked Browsers 
    blocked_browsers = Browser.objects.filter( is_blocked = True ).values('browser_name')
    browser_dict = dict(enumerate(blocked_browsers))
    browser_list = []

    for id in browser_dict:
        for uid in browser_dict[id]:
            bro_list = browser_dict[id][uid]
            browser_list.append(bro_list)

    # Safari is not exposes itself in Sec-Ch-Ua,
    safari_blocked = False
    if "Safari" in browser_list:
        safari_blocked = True
        browser_list.remove("Safari")

    # Checking whether browser is blocked or not 
    for browser in browser_list:
        check_blocked =  browser in stin
        if check_blocked:
            return(browser)
    
    # if none of above browser then check safari 
    if safari_blocked and "Safari" in stin:
        return("Safari")

    # if the browser is not blocked 
    return(False)

