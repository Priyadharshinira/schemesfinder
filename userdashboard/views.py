from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import GeneralUser
from .serializers import EditProfileSerializer

class EditProfileView(APIView):
    def put(self, request, email):
        try:
            user = GeneralUser.objects.get(email=email)
        except GeneralUser.DoesNotExist:
            return Response({'error': 'User not found'}, status=status.HTTP_404_NOT_FOUND)

        serializer = EditProfileSerializer(user, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({'message': 'Profile updated successfully'})
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
