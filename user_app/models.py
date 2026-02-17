from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15, blank=True, null=True)
    birth_date = models.DateField(null=True, blank=True)
    diagnosed_pcos = models.BooleanField(default=False)
    diagnosed_date = models.DateField(null=True, blank=True)

    pcos_type = models.CharField(
        max_length=40,
        choices=[
            ('insulin_resistant', 'Insulin Resistant'),
            ('post_pill', 'Post-Pill PCOS'),
            ('adrenal', 'Adrenal PCOS'),
            ('inflammatory', 'Inflammatory PCOS'),
            ('hidden', 'Hidden PCOS'),
            ('unknown', 'Not diagnosed / Unknown'),
        ],
        default='unknown',
    )

    height_cm = models.FloatField(null=True, blank=True)
    starting_weight_kg = models.FloatField(null=True, blank=True)
    current_weight_kg = models.FloatField(null=True, blank=True)

    primary_goal = models.CharField(
        max_length=60,
        choices=[
            ('weight_loss', 'Weight loss'),
            ('fertility', 'Improve fertility'),
            ('acne_hair', 'Reduce acne & hair'),
            ('energy_mood', 'Better energy & mood'),
            ('cycle_regular', 'Regular cycles'),
            ('general', 'General management'),
        ],
        default='general',
    )

    # 🔹 Optional: Referral code for growth strategy
    referral_code = models.CharField(max_length=10, unique=True, null=True, blank=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

    def __str__(self):
        return self.email or self.username



