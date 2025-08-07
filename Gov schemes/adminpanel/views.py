from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import AdminUser
from .serializers import AdminLoginSerializer
from .models import GeneralUser
from .serializers import SignupSerializer
from .serializers import UserLoginSerializer





# Create your views here.
class AdminLoginView(APIView):
    def post(self, request):
        serializer = AdminLoginSerializer(data=request.data)
        if serializer.is_valid():
            userid = serializer.validated_data['userid']
            password = serializer.validated_data['password']
            try:
                admin = AdminUser.objects.get(userid=userid, password=password)
                return Response({'message': 'Login successful'}, status=status.HTTP_200_OK)
            except AdminUser.DoesNotExist:
                return Response({'error': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class SignupView(APIView):
    def post(self, request):
        serializer = SignupSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'message': 'Signup successful'}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class UserLoginView(APIView):
    def post(self, request):
        serializer = UserLoginSerializer(data=request.data)
        if serializer.is_valid():
            email= serializer.validated_data['email']
            password = serializer.validated_data['password']

            try:
                user = GeneralUser.objects.get(email=email)
                if password==user.password: 
                    return Response({'message': 'User login successful'}, status=status.HTTP_200_OK)
                else:
                    return Response({'error': 'Invalid password'}, status=status.HTTP_401_UNAUTHORIZED)
            except GeneralUser.DoesNotExist:
                return Response({'error': 'Invalid username'}, status=status.HTTP_401_UNAUTHORIZED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
