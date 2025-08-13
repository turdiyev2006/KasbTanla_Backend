from django.urls import path
from .views import RegisterView, LoginView, MeView, CustomTokenObtainPairView
from rest_framework_simplejwt.views import TokenRefreshView

urlpatterns = [
    path("accounts/register/", RegisterView.as_view()),
    path("accounts/login/", LoginView.as_view()),
    path("accounts/token/refresh/", TokenRefreshView.as_view()),
    path("accounts/me/", MeView.as_view()),
    path('login/', CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]
