from django.urls import include, path
from .views import AdminLoginView,SignupView,UserLoginView

urlpatterns = [
    path('admin-login/', AdminLoginView.as_view(), name='admin-login'),
    path('signup/', SignupView.as_view(), name='signup'),
    path('userlogin/', UserLoginView.as_view(), name='user-login'),
    path('api/', include('userdashboard.urls')), 
]

