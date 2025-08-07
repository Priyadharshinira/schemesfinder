from rest_framework import serializers
from .models import AdminUser
from .models import GeneralUser

class AdminLoginSerializer(serializers.Serializer):
    userid = serializers.CharField()
    password = serializers.CharField()

class SignupSerializer(serializers.ModelSerializer):
    class Meta:
        model = GeneralUser
        fields = ['name', 'email', 'password']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        return GeneralUser.objects.create(**validated_data)

class UserLoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField()