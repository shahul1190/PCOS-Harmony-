from rest_framework import viewsets, permissions
from .models import CustomUser
from .serializers import UserSerializer


class UserViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows users to view or edit their own profile.
    Restricts access so each user can only see and update their own data.
    """
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # Only allow the logged-in user to see their own profile
        return CustomUser.objects.filter(id=self.request.user.id)

    def perform_create(self, serializer):
        # Allow API registration if needed
        serializer.save()

    def perform_update(self, serializer):
        # Ensure users can only update their own profile
        serializer.save()

