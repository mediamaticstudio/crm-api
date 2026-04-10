from django.urls import path
from .views import LoginView,LogoutView, ForgotPasswordView, ResetPasswordView, UserDropdownView, ASCLoginView, ASCCredentialManagerView


urlpatterns = [
    path("login/", LoginView.as_view(), name="login"),
    path("asc-login-api/", ASCLoginView.as_view(), name="asc_login"),
    path("asc-credentials/", ASCCredentialManagerView.as_view(), name="asc_credentials"),
    path("asc-credentials/<int:pk>/", ASCCredentialManagerView.as_view(), name="asc_credentials_detail"),
    path("logout/", LogoutView.as_view(), name="logout"),
    path("userlist/", UserDropdownView.as_view(), name="userlist"),


    path("forgot-password/", ForgotPasswordView.as_view()),
    path("reset-password/<uuid:token>/", ResetPasswordView.as_view()),
]