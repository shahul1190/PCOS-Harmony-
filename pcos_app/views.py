from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from datetime import timedelta

from .models import (
    DailyLog, CycleEntry, Recommendation, Subscription,
    Post, Comment, Appointment, Badge, Streak, Referral
)
from .forms import (
    DailyLogForm, CycleEntryForm, PostForm, CommentForm,
    AppointmentForm, ReferralForm
)
from .services.ai_coach import generate_ai_suggestions

# DRF imports
from rest_framework import viewsets, permissions
from .serializers import (
    DailyLogSerializer, CycleEntrySerializer, RecommendationSerializer,
    SubscriptionSerializer, PostSerializer, CommentSerializer,
    AppointmentSerializer, BadgeSerializer, StreakSerializer, ReferralSerializer
)

# 🔹 Utility: Check Premium Subscription
def has_premium(user):
    try:
        return user.subscription.plan == "premium" and user.subscription.active
    except Subscription.DoesNotExist:
        return False

# 🔹 Dashboard
@login_required
def dashboard(request):
    user = request.user
    today = timezone.now().date()

    logs = DailyLog.objects.filter(user=user, date__gte=today - timedelta(days=90)).order_by('date')
    cycles = CycleEntry.objects.filter(user=user).order_by('-start_date')[:6]

    dates = [log.date.strftime('%d %b') for log in logs]
    severities = [log.severity for log in logs]
    energies = [log.energy_level for log in logs]

    insights = []
    if logs:
        avg_severity = sum(severities) / len(severities)
        if avg_severity >= 7:
            insights.append("Recent symptom severity is quite high — consider discussing with your doctor.")

    if has_premium(user):
        ai_suggestions = generate_ai_suggestions(user, logs)
        for category, suggestion in ai_suggestions:
            # ✅ Duplicate check using date field
            if not Recommendation.objects.filter(user=user, date=today, suggestion=suggestion).exists():
                Recommendation.objects.create(user=user, suggestion=suggestion, category=category)
        insights.extend([s for _, s in ai_suggestions])
    else:
        insights.append("Upgrade to Premium to unlock personalized AI health coaching.")

    context = {
        'recent_logs': logs[:10],
        'recent_cycles': cycles,
        'chart_dates': dates,
        'chart_severities': severities,
        'chart_energies': energies,
        'insights': insights,
        'form_daily': DailyLogForm(initial={'date': today}),
    }
    return render(request, 'tracker/dashboard.html', context)

# 🔹 Recommendations Page
@login_required
def recommendations_page(request):
    user = request.user
    today = timezone.now().date()
    logs = DailyLog.objects.filter(user=user).order_by('-date')[:30]

    # ✅ Optionally generate fresh suggestions here too
    if has_premium(user):
        ai_suggestions = generate_ai_suggestions(user, logs)
        for category, suggestion in ai_suggestions:
            if not Recommendation.objects.filter(user=user, date=today, suggestion=suggestion).exists():
                Recommendation.objects.create(user=user, suggestion=suggestion, category=category)

    recommendations = Recommendation.objects.filter(user=user).order_by('-created_at')
    return render(request, 'tracker/recommendations.html', {'recommendations': recommendations})

# (rest of your views remain unchanged)



# 🔹 Daily Log (fixed to avoid IntegrityError)
@login_required
def log_daily(request):
    if request.method == 'POST':
        form = DailyLogForm(request.POST)
        if form.is_valid():
            instance = form.save(commit=False)
            instance.user = request.user
            if not instance.symptoms:
                instance.symptoms = []

            existing_log = DailyLog.objects.filter(user=request.user, date=instance.date).first()
            if existing_log:
                existing_log.symptoms = instance.symptoms
                existing_log.severity = instance.severity
                existing_log.energy_level = instance.energy_level
                existing_log.sleep_hours = instance.sleep_hours
                existing_log.notes = instance.notes
                existing_log.save()
            else:
                instance.save()

            return redirect('dashboard')
    else:
        form = DailyLogForm(initial={'date': timezone.now().date()})
    return render(request, 'tracker/log_daily.html', {'form': form})


# 🔹 Cycle Log
@login_required
def log_cycle(request):
    if request.method == 'POST':
        form = CycleEntryForm(request.POST)
        if form.is_valid():
            instance = form.save(commit=False)
            instance.user = request.user
            instance.save()
            return redirect('dashboard')
    else:
        form = CycleEntryForm()
    return render(request, 'tracker/log_cycle.html', {'form': form})





# 🔹 Subscriptions Page
@login_required
def subscriptions_page(request):
    return render(request, 'tracker/subscriptions.html')


# 🔹 Community Posts Page
@login_required
def posts_page(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.user = request.user
            post.save()
            return redirect('posts_page')
    else:
        form = PostForm()
    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'tracker/posts.html', {'posts': posts, 'form': form})


# 🔹 Appointments Page
@login_required
def appointments_page(request):
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appt = form.save(commit=False)
            appt.user = request.user
            appt.save()
            return redirect('appointments_page')
    else:
        form = AppointmentForm()
    appointments = Appointment.objects.filter(user=request.user).order_by('-scheduled_time')
    return render(request, 'tracker/appointments.html', {'appointments': appointments, 'form': form})


# 🔹 Badges Page
@login_required
def badges_page(request):
    badges = Badge.objects.filter(user=request.user).order_by('-earned_at')
    earned_count = badges.count()
    return render(request, 'tracker/badges.html', {
        'badges': badges,
        'earned_count': earned_count
    })



# 🔹 Referrals Page
@login_required
def referrals_page(request):
    if request.method == 'POST':
        form = ReferralForm(request.POST)
        if form.is_valid():
            referral = form.save(commit=False)
            referral.user = request.user
            referral.save()
            return redirect('referrals_page')
    else:
        form = ReferralForm()
    referrals = Referral.objects.filter(user=request.user)
    return render(request, 'tracker/referrals.html', {'referrals': referrals, 'form': form})


# 🔹 Premium Upgrade View
@login_required
def upgrade_premium(request):
    subscription, created = Subscription.objects.get_or_create(user=request.user)
    subscription.plan = "premium"
    subscription.active = True
    subscription.start_date = timezone.now().date()
    subscription.save()
    return redirect("dashboard")


# 🔹 DRF API Views
class DailyLogViewSet(viewsets.ModelViewSet):
    serializer_class = DailyLogSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return DailyLog.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        symptoms = serializer.validated_data.get('symptoms', [])
        if symptoms is None:
            symptoms = []
        elif not isinstance(symptoms, list):
            symptoms = [symptoms]
        serializer.save(user=self.request.user, symptoms=symptoms)


class CycleEntryViewSet(viewsets.ModelViewSet):
    serializer_class = CycleEntrySerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return CycleEntry.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class RecommendationViewSet(viewsets.ModelViewSet):
    serializer_class = RecommendationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Recommendation.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class SubscriptionViewSet(viewsets.ModelViewSet):
    serializer_class = SubscriptionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Subscription.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        subscription, created = Subscription.objects.get_or_create(user=self.request.user)
        subscription.plan = serializer.validated_data.get("plan", subscription.plan)
        subscription.active = serializer.validated_data.get("active", subscription.active)
        subscription.end_date = serializer.validated_data.get("end_date", subscription.end_date)
        subscription.save()


class PostViewSet(viewsets.ModelViewSet):
    serializer_class = PostSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Post.objects.all()

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class CommentViewSet(viewsets.ModelViewSet):
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Comment.objects.all()

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class AppointmentViewSet(viewsets.ModelViewSet):
    serializer_class = AppointmentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Appointment.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class BadgeViewSet(viewsets.ModelViewSet):
    serializer_class = BadgeSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Badge.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class StreakViewSet(viewsets.ModelViewSet):
    serializer_class = StreakSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Streak.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class ReferralViewSet(viewsets.ModelViewSet):
    serializer_class = ReferralSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Referral.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

