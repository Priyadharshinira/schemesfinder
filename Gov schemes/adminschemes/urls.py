from django.urls import path
from . import views

urlpatterns = [
    path('create/', views.create_scheme, name='create-scheme'),
    path('Getschemes/', views.get_all_schemes, name='get-schemes'),
    path('updateschemes/<int:pk>/', views.scheme_detail, name='scheme-detail'),  # GET and PUT
]