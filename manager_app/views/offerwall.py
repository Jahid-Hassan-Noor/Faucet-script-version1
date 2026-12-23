from django.shortcuts import render , redirect
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.http import HttpResponseRedirect
from manager_app.models import Feature, Offerwall, Pending_offerwall
from django.core.paginator import Paginator
from manager_app.offerwall_manager import offerwall_payment
from home.models import Setting


@staff_member_required(login_url='error500')
def manager_offerwall(request):
    feature_settings = Feature.objects.get( feature_name = "offerwall" )
    pending_offerwalls = Pending_offerwall.objects.all().order_by('offerwall_points')
    paginator = Paginator(pending_offerwalls, 50)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    offerwall_exp_setting = Setting.objects.get( setting_name = "offerwall_exp_reward" )
    offerwall_exp = offerwall_exp_setting.setting_value

    context = {
        "feature_settings": feature_settings,
        "pending_offerwalls": page_obj,
        "offerwall_exp" : offerwall_exp,
    }
    if request.method == 'POST':
        offerwall_exp = request.POST.get('offerwall_exp')
        feature_checkbox = request.POST.get('feature_checkbox')
        feature_title = request.POST.get('feature_title')
        feature_description = request.POST.get('feature_description')
        feature_top_ads = request.POST.get('feature_top_ads')
        feature_bottom_ads = request.POST.get('feature_bottom_ads')
        feature_left_ads = request.POST.get('feature_left_ads')
        feature_right_ads = request.POST.get('feature_right_ads')

        checkbox_value = feature_checkbox == "on"

        try:
            offerwall_exp = int(offerwall_exp)
        except Exception:
            messages.warning(request, "Please enter a valid amount. Offerwall Exp Reward should be an Integer.")
            return HttpResponseRedirect(request.path_info)

        Feature.objects.filter( feature_name = "offerwall" ).update(  
                    is_on = checkbox_value,
                    feature_title = feature_title,
                    feature_description = feature_description,
                    top_ads = feature_top_ads,
                    bottom_ads = feature_bottom_ads,
                    left_ads = feature_left_ads,
                    right_ads = feature_right_ads,
                )
        Setting.objects.filter( setting_name = "offerwall_exp_reward" ).update(  
                    setting_value = offerwall_exp,
                )

        messages.success(request, "Updated Successfully.")
        return HttpResponseRedirect(request.path_info)

    return render(request , "manager/offerwall.html", context)


@staff_member_required(login_url='error500')
def manager_manage_offerwalls(request):
    offerwalls = Offerwall.objects.all()

    context = {
        "offerwalls": offerwalls,
    }
    
    if request.method == 'POST':
        offerwall_status = request.POST.get('offerwall_status')
        offerwall_name = request.POST.get('offerwall_name')
        offerwall_description = request.POST.get('offerwall_description')
        offerwall_image_with_extension = request.POST.get('offerwall_image_with_extension')
        offerwall_secret_key = request.POST.get('offerwall_secret_key')
        offerwall_public_key = request.POST.get('offerwall_public_key')


        checkbox_value = offerwall_status == "on"

        Offerwall.objects.filter( offerwall_name = offerwall_name ).update( 
                is_on = checkbox_value,
                offerwall_description = offerwall_description,
                offerwall_image_with_extension = offerwall_image_with_extension,
                offerwall_secret_key = offerwall_secret_key,
                offerwall_public_key = offerwall_public_key,
                )

        messages.success(request, "Updated Successfully.")
        return HttpResponseRedirect(request.path_info)

    return render(request , "manager/manage_offerwalls.html", context)


@staff_member_required(login_url='error500')
def manager_pending_offerwall_details(request, uid):
    pending_offerwall = Pending_offerwall.objects.get(uid = uid)
    offerwall_name = pending_offerwall.offerwall_name
    offerwall = Offerwall.objects.get(offerwall_name = offerwall_name)

    context = {
        "pending_offerwall": pending_offerwall,
        "offerwall": offerwall,
    }
    
    return render(request , "manager/offerwall_manager.html", context)



@staff_member_required(login_url='error500')
def manager_confirm_pending_offerwall(request, uid):
    pending_offerwall = Pending_offerwall.objects.get(uid = uid)

    if pending_offerwall:
        reward = pending_offerwall.offerwall_points
        offerwall_name = pending_offerwall.offerwall_name
        other_details = pending_offerwall.other_details
        title = pending_offerwall.title
        message = pending_offerwall.message
        username = pending_offerwall.username
        offerwall_payment(username, reward, offerwall_name, other_details, title, message)
        pending_offerwall.delete()
        messages.success(request, "Confirmed Successfully.")
    else:
        messages.success(request, "Pending Offerwall was not found.")

    return redirect("manager_offerwall")



@staff_member_required(login_url='error500')
def manager_delete_pending_offerwall(request, uid):
    pending_offerwall = Pending_offerwall.objects.get(uid = uid)
    if pending_offerwall:
        pending_offerwall.delete()
        messages.success(request, "Deleted Successfully.")
    else:
        messages.success(request, "Pending Offerwall was not found.")

    return redirect("manager_offerwall")
