from rest_framework import generics, permissions
from .serializers import RegisterSerializer


class RegisterView(generics.CreateAPIView):
    """
    POST /api/users/register/
    Creates a new user with a securely hashed password.
    """
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]
