from rest_framework import serializers
from .models import CustomUser


class UserSerializer(serializers.ModelSerializer):
    """
    Serializer for CustomUser model.
    Exposes PCOS-specific fields, health metrics, and referral code.
    """
    class Meta:
        model = CustomUser
        fields = [
            'id',
            'email',
            'username',
            'phone',
            'birth_date',
            'diagnosed_pcos',
            'diagnosed_date',
            'pcos_type',
            'height_cm',
            'starting_weight_kg',
            'current_weight_kg',
            'primary_goal',
            'referral_code',   # 🔹 Added referral code support
        ]
        read_only_fields = ['id', 'email', 'username']

