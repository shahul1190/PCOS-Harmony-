from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import CustomUserCreationForm, CustomLoginForm
from django.contrib.auth import login, authenticate

def register_view(request):
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Re-authenticate to set backend
            raw_password = form.cleaned_data.get("password1")
            user = authenticate(username=user.username, password=raw_password)
            if user is not None:
                login(request, user)
                return redirect("dashboard")
    else:
        form = CustomUserCreationForm()
    return render(request, "user_app/register.html", {"form": form})



def login_view(request):
    """
    Handle user login. Redirects to dashboard after successful login.
    """
    if request.method == "POST":
        form = CustomLoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Welcome back, {user.username}!")
            return redirect("dashboard")  # Redirect to PCOS dashboard after login
        else:
            messages.error(request, "Invalid login credentials. Please try again.")
    else:
        form = CustomLoginForm()
    return render(request, "user_app/login.html", {"form": form})


def logout_view(request):
    """
    Handle user logout. Redirects to login page after logout.
    """
    logout(request)
    messages.info(request, "You have been logged out successfully.")
    return redirect("login")


@login_required
def profile_view(request):
    """
    Display the logged-in user's profile.
    Includes PCOS-specific fields and referral code if available.
    """
    user = request.user
    context = {
        "user": user,
        "pcos_type": getattr(user, "pcos_type", None),
        "primary_goal": getattr(user, "primary_goal", None),
        "referral_code": getattr(user, "referral_code", None),
    }
    return render(request, "user_app/profile.html", context)



