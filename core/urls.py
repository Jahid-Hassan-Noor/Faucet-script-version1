from django.contrib import admin
from django.urls import path,include
from django.conf import settings 
from django.conf.urls.static import static

urlpatterns = [
    path('', include('home.urls')),
    path('user/', include('user_app.urls')),
    path('manager/', include('manager_app.urls')),
    path('manager/', include('notifications.urls')),
    path('captcha/', include('captcha.urls')),
    path('super_admin/', admin.site.urls),
]+ static (settings.MEDIA_URL, document_root=settings.
MEDIA_ROOT)


handler404 = 'home.views.error404'
handler500 = 'home.views.error500'
handler403 = 'home.views.error403'