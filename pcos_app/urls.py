from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

# API router
router = DefaultRouter()
router.register(r'api/dailylogs', views.DailyLogViewSet, basename='dailylog')
router.register(r'api/cycles', views.CycleEntryViewSet, basename='cycleentry')
router.register(r'api/recommendations', views.RecommendationViewSet, basename='recommendation')
router.register(r'api/subscriptions', views.SubscriptionViewSet, basename='subscription')
router.register(r'api/posts', views.PostViewSet, basename='post')
router.register(r'api/comments', views.CommentViewSet, basename='comment')
router.register(r'api/appointments', views.AppointmentViewSet, basename='appointment')
router.register(r'api/badges', views.BadgeViewSet, basename='badge')
router.register(r'api/streaks', views.StreakViewSet, basename='streak')
router.register(r'api/referrals', views.ReferralViewSet, basename='referral')

urlpatterns = [
    # HTML views
    path('dashboard/', views.dashboard, name='dashboard'),
    path('log-daily/', views.log_daily, name='log_daily'),
    path('log-cycle/', views.log_cycle, name='log_cycle'),

    # New HTML pages for APIs
    path('recommendations/', views.recommendations_page, name='recommendations_page'),
    path('subscriptions/', views.subscriptions_page, name='subscriptions_page'),
    path('posts/', views.posts_page, name='posts_page'),
    path('appointments/', views.appointments_page, name='appointments_page'),
    path('badges/', views.badges_page, name='badges_page'),
    path('referrals/', views.referrals_page, name='referrals_page'),

    # ✅ New route for upgrading to Premium
    path('upgrade-premium/', views.upgrade_premium, name='upgrade_premium'),

    # API endpoints
    path('', include(router.urls)),
]





