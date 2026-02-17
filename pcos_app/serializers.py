from rest_framework import serializers
from .models import (
    DailyLog, CycleEntry, Recommendation, Subscription,
    Post, Comment, Appointment, Badge, Streak, Referral
)


# 🔹 Daily Log Serializer
class DailyLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = DailyLog
        fields = [
            'id', 'user', 'date', 'symptoms', 'severity',
            'energy_level', 'sleep_hours', 'notes', 'created_at'
        ]
        read_only_fields = ['id', 'user', 'created_at']

    def validate_symptoms(self, value):
        """Ensure symptoms is always a list for JSONField safety."""
        if value is None:
            return []
        if not isinstance(value, list):
            return [value]
        return value

    def to_representation(self, instance):
        """Ensure API always returns symptoms as a list."""
        data = super().to_representation(instance)
        if data.get('symptoms') is None:
            data['symptoms'] = []
        return data


# 🔹 Cycle Entry Serializer
class CycleEntrySerializer(serializers.ModelSerializer):
    class Meta:
        model = CycleEntry
        fields = [
            'id', 'user', 'start_date', 'end_date', 'flow',
            'notes', 'created_at'
        ]
        read_only_fields = ['id', 'user', 'created_at']


# 🔹 Recommendation Serializer (AI Suggestions)
class RecommendationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Recommendation
        fields = ['id', 'user', 'date', 'suggestion', 'category', 'created_at']
        read_only_fields = ['id', 'user', 'created_at']


# 🔹 Subscription Serializer (Monetization)
class SubscriptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Subscription
        fields = ['id', 'user', 'plan', 'start_date', 'end_date', 'active']
        read_only_fields = ['id', 'user', 'start_date']


# 🔹 Community Forum Serializers
class PostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = ['id', 'user', 'title', 'content', 'created_at']
        read_only_fields = ['id', 'user', 'created_at']


class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ['id', 'post', 'user', 'content', 'created_at']
        read_only_fields = ['id', 'user', 'created_at']


# 🔹 Telemedicine Serializer
class AppointmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appointment
        fields = ['id', 'user', 'doctor_name', 'scheduled_time', 'status', 'notes']
        read_only_fields = ['id', 'user']


# 🔹 Gamification Serializers
class BadgeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Badge
        fields = ['id', 'user', 'name', 'description', 'earned_at']
        read_only_fields = ['id', 'user', 'earned_at']


class StreakSerializer(serializers.ModelSerializer):
    class Meta:
        model = Streak
        fields = ['id', 'user', 'days_count', 'last_logged']
        read_only_fields = ['id', 'user']


# 🔹 Referral Serializer (Growth Strategy)
class ReferralSerializer(serializers.ModelSerializer):
    # If you want to allow adding referred users via API, make this writable
    referred_users = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=Referral._meta.get_field('referred_users').related_model.objects.all()
    )

    class Meta:
        model = Referral
        fields = ['id', 'user', 'code', 'referred_users', 'reward_claimed']
        read_only_fields = ['id', 'user']

