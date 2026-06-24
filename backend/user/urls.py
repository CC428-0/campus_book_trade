from django.urls import path
from .views import RegisterView

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
]

urlpatterns += [
    path('profile/', ProfileView.as_view(), name='profile'),
]