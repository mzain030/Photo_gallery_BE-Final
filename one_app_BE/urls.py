from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from photos.views import PhotoViewSet
router = DefaultRouter()
router.register("photos", PhotoViewSet, basename="photos")

from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('accounts.urls')),  # accounts app ke routes include
     path("api/", include(router.urls)),
]



urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
