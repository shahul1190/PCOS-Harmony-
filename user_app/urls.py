from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import register_view, login_view, logout_view, profile_view
from .api_views import UserViewSet

# 🔹 DRF router for user API
router = DefaultRouter()
router.register(r'api/users', UserViewSet, basename='user')

urlpatterns = [
    # 🔹 HTML views
    path("register/", register_view, name="register"),
    path("", login_view, name="login"),  # default route -> login
    path("logout/", logout_view, name="logout"),
    path("profile/", profile_view, name="profile"),

    # 🔹 API endpoints
    path("", include(router.urls)),
]

