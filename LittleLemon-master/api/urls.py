from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import MenuItemViewSet, TableBookingViewSet, register

router = DefaultRouter()
router.register(r"menu-items", MenuItemViewSet, basename="menuitem")
router.register(r"bookings", TableBookingViewSet, basename="booking")

urlpatterns = [
    path("", include(router.urls)),
    path("auth/register/", register, name="register"),
    path("auth/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("auth/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
]
