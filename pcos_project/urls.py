"""
URL configuration for pcos_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from pcos_app.views import (
    DailyLogViewSet,
    CycleEntryViewSet,
    RecommendationViewSet,
    SubscriptionViewSet,
    PostViewSet,
    CommentViewSet,
    AppointmentViewSet,
    BadgeViewSet,
    StreakViewSet,
    ReferralViewSet,
)
from user_app.api_views import UserViewSet

# 🔹 DRF router for API endpoints
router = DefaultRouter()
router.register(r'dailylogs', DailyLogViewSet, basename='dailylog')
router.register(r'cycles', CycleEntryViewSet, basename='cycle')
router.register(r'recommendations', RecommendationViewSet, basename='recommendation')
router.register(r'subscriptions', SubscriptionViewSet, basename='subscription')
router.register(r'posts', PostViewSet, basename='post')
router.register(r'comments', CommentViewSet, basename='comment')
router.register(r'appointments', AppointmentViewSet, basename='appointment')
router.register(r'badges', BadgeViewSet, basename='badge')
router.register(r'streaks', StreakViewSet, basename='streak')
router.register(r'referrals', ReferralViewSet, basename='referral')
router.register(r'users', UserViewSet, basename='user')

urlpatterns = [
    # 🔹 Admin
    path('admin/', admin.site.urls),

    # 🔹 HTML views
    path('pcos/', include('pcos_app.urls')),       # PCOS app HTML views (dashboard, logs, etc.)
    path('', include('user_app.urls')),            # User app HTML views (login/register/profile)

    # 🔹 Authentication (django-allauth)
    path('accounts/', include('allauth.urls')),

    # 🔹 API endpoints
    path('api/', include(router.urls)),
]




