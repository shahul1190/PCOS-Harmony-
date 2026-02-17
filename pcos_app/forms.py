from django import forms
from .models import DailyLog, CycleEntry, Post, Comment, Appointment, Referral


# 🔹 Daily Log Form
class DailyLogForm(forms.ModelForm):
    # Explicitly define symptoms as a MultipleChoiceField
    SYMPTOM_CHOICES = [
        ('headache', 'Headache'),
        ('fatigue', 'Fatigue'),
        ('bloating', 'Bloating'),
        ('mood_swings', 'Mood Swings'),
        ('cramps', 'Cramps'),
        ('acne', 'Acne'),
        ('insomnia', 'Insomnia'),
    ]

    symptoms = forms.MultipleChoiceField(
        choices=SYMPTOM_CHOICES,
        required=False,
        widget=forms.SelectMultiple(attrs={'class': 'form-select'})
    )

    class Meta:
        model = DailyLog
        fields = ['date', 'symptoms', 'severity', 'energy_level', 'sleep_hours', 'notes']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'severity': forms.NumberInput(attrs={'type': 'range', 'class': 'form-range', 'min': '1', 'max': '10'}),
            'energy_level': forms.NumberInput(attrs={'type': 'range', 'class': 'form-range', 'min': '1', 'max': '10'}),
            'sleep_hours': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.5', 'min': '0', 'max': '24'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

    def clean_symptoms(self):
        """Ensure symptoms always returns a list (JSONField safe)."""
        data = self.cleaned_data.get('symptoms')
        if not data:
            return []  # default empty list
        return data


# 🔹 Cycle Entry Form
class CycleEntryForm(forms.ModelForm):
    class Meta:
        model = CycleEntry
        fields = ['start_date', 'end_date', 'flow', 'notes']
        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'end_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'flow': forms.Select(attrs={'class': 'form-select'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }


# 🔹 Community Forum Forms
class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'content']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
        }


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['content']
        widgets = {
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }


# 🔹 Telemedicine Appointment Form
class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['doctor_name', 'scheduled_time', 'notes']
        widgets = {
            'doctor_name': forms.TextInput(attrs={'class': 'form-control'}),
            'scheduled_time': forms.DateTimeInput(attrs={'type': 'datetime-local', 'class': 'form-control'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }


# 🔹 Referral Form (Optional)
class ReferralForm(forms.ModelForm):
    class Meta:
        model = Referral
        fields = ['code']
        widgets = {
            'code': forms.TextInput(attrs={'class': 'form-control'}),
        }

