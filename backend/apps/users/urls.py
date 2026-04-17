from django.urls import path
from . import views

urlpatterns = [
    # Auth endpoints
    path('send-otp/', views.SendOTPView.as_view(), name='send-otp'),
    path('verify-otp/', views.VerifyOTPView.as_view(), name='verify-otp'),
    path('login/', views.LoginView.as_view(), name='login'),
    path('refresh/', views.RefreshTokenView.as_view(), name='refresh-token'),
    path('logout/', views.LogoutView.as_view(), name='logout'),

    # User endpoints
    path('me/', views.CurrentUserView.as_view(), name='current-user'),
    path('<int:pk>/', views.UserDetailView.as_view(), name='user-detail'),
    path('workers/nearby/', views.NearbyWorkersView.as_view(), name='nearby-workers'),
]
