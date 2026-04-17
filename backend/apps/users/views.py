# Placeholder - will be implemented in API endpoints task
from rest_framework import generics

class SendOTPView(generics.GenericAPIView):
    pass

class VerifyOTPView(generics.GenericAPIView):
    pass

class LoginView(generics.GenericAPIView):
    pass

class RefreshTokenView(generics.GenericAPIView):
    pass

class LogoutView(generics.GenericAPIView):
    pass

class CurrentUserView(generics.RetrieveUpdateAPIView):
    pass

class UserDetailView(generics.RetrieveAPIView):
    pass

class NearbyWorkersView(generics.ListAPIView):
    pass
