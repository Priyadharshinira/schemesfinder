from rest_framework import serializers
from .models import GeneralUser

class EditProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = GeneralUser
        fields = ['username', 'gender', 'dob', 'state', 'city']
