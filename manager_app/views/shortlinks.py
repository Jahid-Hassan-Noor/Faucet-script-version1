from django.shortcuts import render, redirect
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.http import HttpResponseRedirect
from manager_app.models import Feature , Shortlink
from django.core.paginator import Paginator


@staff_member_required(login_url='error500')
def manager_shortlinks(request):
    feature_settings = Feature.objects.get( feature_name = "shortlinks" )
    shortlinks = Shortlink.objects.all().order_by('shortlink_name')
    paginator = Paginator(shortlinks, 15)
    page_number = request.GET.get('page')
    all_shortlinks = paginator.get_page(page_number)

    context = {
        "feature_settings": feature_settings,
        "all_shortlinks": all_shortlinks,
    }
    if request.method == 'POST':
        feature_checkbox = request.POST.get('feature_checkbox')
        feature_title = request.POST.get('feature_title')
        feature_description = request.POST.get('feature_description')
        feature_top_ads = request.POST.get('feature_top_ads')
        feature_bottom_ads = request.POST.get('feature_bottom_ads')
        feature_left_ads = request.POST.get('feature_left_ads')
        feature_right_ads = request.POST.get('feature_right_ads')

        checkbox_value = feature_checkbox == "on"

        Feature.objects.filter( feature_name = "shortlinks" ).update(  
                    is_on = checkbox_value,
                    feature_title = feature_title,
                    feature_description = feature_description,
                    top_ads = feature_top_ads,
                    bottom_ads = feature_bottom_ads,
                    left_ads = feature_left_ads,
                    right_ads = feature_right_ads,
                )


        messages.success(request, "Updated Successfully.")
        return HttpResponseRedirect(request.path_info)

    return render(request , "manager/shortlinks.html", context)

@staff_member_required(login_url='error500')
def manager_create_shortlink(request):

    if request.method == 'POST':
        shortlink_name = request.POST.get('shortlink_name')
        shortlink_website_with_api_link = request.POST.get('shortlink_website_with_api_link')
        shortlink_api = request.POST.get('shortlink_api')
        token_reward = request.POST.get('token_reward')
        energy_reward = request.POST.get('energy_reward')

        try:
            token_reward = float(token_reward)
            energy_reward = float(energy_reward)
        except Exception:
            messages.warning(request, "Please enter a valid amount.")
            return redirect("manager_shortlinks")
        
        #Create the log
        create_ptc_log = Shortlink( 
            shortlink_name = shortlink_name,
            shortlink_website_with_api_link = shortlink_website_with_api_link,
            shortlink_api = shortlink_api,
            token_reward = token_reward,
            energy_reward = energy_reward,
            
        )
        create_ptc_log.save()


        messages.success(request, "Created Successfully.")
        return redirect("manager_shortlinks")
    return redirect("manager_shortlinks")


@staff_member_required(login_url='error500')
def manager_delete_shortlink(request, uid):

    shortlink = Shortlink.objects.get(pk = uid)
    shortlink.delete()
    messages.success(request, "Deleted Successfully.")
    return redirect("manager_shortlinks")


