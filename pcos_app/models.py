from django.db import models
from django.conf import settings
from django.utils import timezone
from django.core.validators import MinValueValidator, MaxValueValidator

# helper for DateField defaults
def today_date():
    return timezone.now().date()

# 🔹 Cycle Tracking
class CycleEntry(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    flow = models.CharField(
        max_length=20,
        choices=[
            ('none', 'No flow'),
            ('spotting', 'Spotting'),
            ('light', 'Light'),
            ('medium', 'Medium'),
            ('heavy', 'Heavy'),
            ('very_heavy', 'Very heavy'),
        ],
        default='none'
    )
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-start_date']

    def __str__(self):
        return f"{self.user.email} - {self.start_date}"

# 🔹 Daily Symptom Logging
class DailyLog(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    date = models.DateField(default=today_date)   # ✅ use helper for clarity
    symptoms = models.JSONField(default=list, blank=True)
    severity = models.PositiveSmallIntegerField(
        default=5,
        validators=[MinValueValidator(1), MaxValueValidator(10)]
    )
    energy_level = models.PositiveSmallIntegerField(
        default=5,
        validators=[MinValueValidator(1), MaxValueValidator(10)]
    )
    sleep_hours = models.FloatField(null=True, blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date']
        unique_together = [['user', 'date']]

    def __str__(self):
        return f"{self.user.email} - {self.date}"

# 🔹 AI Recommendations
class Recommendation(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    date = models.DateField(default=today_date)
    suggestion = models.TextField()
    category = models.CharField(
        max_length=30,
        choices=[
            ('diet', 'Diet'),
            ('exercise', 'Exercise'),
            ('sleep', 'Sleep'),
            ('stress', 'Stress'),
            ('general', 'General'),
        ],
        default='general'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']   # ✅ order by timestamp

    def __str__(self):
        return f"{self.user.email} - {self.category} ({self.date})"

# 🔹 Subscription Model
class Subscription(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    plan = models.CharField(
        max_length=20,
        choices=[('free', 'Free'), ('premium', 'Premium')],
        default='free'
    )
    start_date = models.DateField(default=today_date)
    end_date = models.DateField(null=True, blank=True)
    active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.user.email} - {self.plan}"

# 🔹 Community Forum
class Post(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} by {self.user.email}"

class Comment(models.Model):
    post = models.ForeignKey(Post, related_name="comments", on_delete=models.CASCADE)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Comment by {self.user.email} on {self.post.title}"

# 🔹 Telemedicine
class Appointment(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    doctor_name = models.CharField(max_length=100)
    scheduled_time = models.DateTimeField()
    status = models.CharField(
        max_length=20,
        choices=[('pending', 'Pending'), ('confirmed', 'Confirmed'), ('completed', 'Completed')],
        default='pending'
    )
    notes = models.TextField(blank=True)

    def __str__(self):
        return f"{self.user.email} with {self.doctor_name} at {self.scheduled_time}"

# 🔹 Gamification
class Badge(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    name = models.CharField(max_length=50)
    description = models.TextField()
    category = models.CharField(
        max_length=30,
        choices=[('logging', 'Logging'), ('community', 'Community'), ('health', 'Health')],
        default='logging'
    )
    icon = models.CharField(max_length=50, default="fa-medal")  # Font Awesome icon
    progress_required = models.PositiveIntegerField(default=1)  # e.g., logs needed
    earned_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.email} earned {self.name}"


class Streak(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    days_count = models.PositiveIntegerField(default=0)
    last_logged = models.DateField(default=today_date)

    def __str__(self):
        return f"{self.user.email} streak: {self.days_count} days"

# 🔹 Referral System
class Referral(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    code = models.CharField(max_length=10, unique=True)
    referred_users = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name="referrals")
    reward_claimed = models.BooleanField(default=False)

    def __str__(self):
        return f"Referral by {self.user.email} - Code: {self.code}"


