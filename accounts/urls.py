from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import AuthViewSet
from .views import CurrentUserView

router = DefaultRouter()
router.register(r'auth', AuthViewSet, basename='auth')

urlpatterns = [
    path('', include(router.urls)),
    path("auth/user/", CurrentUserView.as_view(), name="current-user"),
]
