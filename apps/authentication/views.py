from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from django.contrib.auth import get_user_model
from django.utils import timezone
from datetime import timedelta
from .models import Session, Role
from .serializers import (
    UserRegistrationSerializer, 
    UserLoginSerializer, 
    UserSerializer, 
    UserUpdateSerializer
)
from .utils import generate_jwt_token
import uuid

User = get_user_model()


@api_view(['POST'])
@permission_classes([AllowAny])
def register(request):
    serializer = UserRegistrationSerializer(data=request.data)
    if serializer.is_valid():
        try:
            user = serializer.save()
            user_role = Role.objects.get(name='user')
            user.role = user_role
            user.save()
            
            return Response({
                'status': 'success',
                'data': UserSerializer(user).data
            }, status=status.HTTP_201_CREATED)
        except Exception as e:
            return Response({
                'status': 'error',
                'message': str(e)
            }, status=status.HTTP_400_BAD_REQUEST)
    
    return Response({
        'status': 'error',
        'message': 'Invalid data',
        'errors': serializer.errors
    }, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([AllowAny])
def login(request):
    serializer = UserLoginSerializer(data=request.data)
    if serializer.is_valid():
        email = serializer.validated_data['email']
        password = serializer.validated_data['password']
        
        try:
            user = User.objects.get(email=email)
            if not user.is_active:
                return Response({
                    'status': 'error',
                    'message': 'Account is deactivated'
                }, status=status.HTTP_403_FORBIDDEN)
            
            if user.check_password(password):
                token = generate_jwt_token(user)
                session_id = uuid.uuid4()
                expire_at = timezone.now() + timedelta(hours=24)
                
                Session.objects.create(
                    session_id=session_id,
                    user=user,
                    token=token,
                    expire_at=expire_at
                )
                
                response = Response({
                    'status': 'success',
                    'data': {
                        'token': token,
                        'user': UserSerializer(user).data,
                        'expires_at': expire_at.isoformat()
                    }
                })
                
                response.set_cookie(
                    'sessionid',
                    str(session_id),
                    max_age=86400,
                    httponly=True,
                    secure=False,
                    samesite='Strict'
                )
                
                return response
            else:
                return Response({
                    'status': 'error',
                    'message': 'Invalid credentials'
                }, status=status.HTTP_401_UNAUTHORIZED)
        except User.DoesNotExist:
            return Response({
                'status': 'error',
                'message': 'Invalid credentials'
            }, status=status.HTTP_401_UNAUTHORIZED)
    
    return Response({
        'status': 'error',
        'message': 'Invalid data',
        'errors': serializer.errors
    }, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout(request):
    session_id = request.COOKIES.get('sessionid')
    if session_id:
        try:
            session = Session.objects.get(session_id=session_id)
            session.delete()
        except Session.DoesNotExist:
            pass
    
    response = Response({
        'status': 'success',
        'message': 'Successfully logged out'
    })
    response.delete_cookie('sessionid')
    return response


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def me(request):
    return Response({
        'status': 'success',
        'data': UserSerializer(request.user).data
    })


@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def update_profile(request):
    serializer = UserUpdateSerializer(request.user, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response({
            'status': 'success',
            'data': UserSerializer(request.user).data
        })
    
    return Response({
        'status': 'error',
        'message': 'Invalid data',
        'errors': serializer.errors
    }, status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_account(request):
    request.user.soft_delete()
    
    session_id = request.COOKIES.get('sessionid')
    if session_id:
        try:
            session = Session.objects.get(session_id=session_id)
            session.delete()
        except Session.DoesNotExist:
            pass
    
    response = Response({
        'status': 'success',
        'message': 'Account successfully deleted'
    })
    response.delete_cookie('sessionid')
    return response