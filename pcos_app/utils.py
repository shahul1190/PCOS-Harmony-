from .models import Subscription

def has_premium(user):
    """
    Utility function to check if a user has an active premium subscription.
    Returns True if the user has a premium plan and it's active, otherwise False.
    """
    try:
        return user.subscription.plan == "premium" and user.subscription.active
    except (Subscription.DoesNotExist, AttributeError):
        return False

