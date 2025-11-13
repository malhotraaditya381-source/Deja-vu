from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include
from store import views as store_views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", store_views.index, name="index"),
    path("accounts/", include("django.contrib.auth.urls")),
    path("accounts/signup/", store_views.signup_view, name="signup"),
    path("", include("store.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
