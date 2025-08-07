from django.urls import path
from .views import EditProfileView

urlpatterns = [
    path('edit-profile/<str:email>/', EditProfileView.as_view(), name='edit-profile'),
]
