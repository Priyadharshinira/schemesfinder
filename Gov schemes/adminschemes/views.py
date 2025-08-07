from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Scheme
from .serializers import SchemeSerializer

# CREATE a new scheme
@api_view(['POST'])
def create_scheme(request):
    serializer = SchemeSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# FETCH all schemes
@api_view(['GET'])
def get_all_schemes(request):
    schemes = Scheme.objects.all()
    serializer = SchemeSerializer(schemes, many=True)
    return Response(serializer.data)

# FETCH or UPDATE a single scheme by ID
@api_view(['GET', 'PUT'])
def scheme_detail(request, pk):
    try:
        scheme = Scheme.objects.get(pk=pk)
    except Scheme.DoesNotExist:
        return Response({'error': 'Scheme not found'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = SchemeSerializer(scheme)
        return Response(serializer.data)

    elif request.method == 'PUT':
        serializer = SchemeSerializer(scheme, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
