import logging
from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from .serializers import RegisterSerializer, VerifyOTPSerializer , LoginSerializer , ChangePasswordSerializer , ForgotPasswordSerializer  , SetNewPasswordSerializer , GetProfileSerializer ,UpdateProfileSerializer ,UserInformationSerializer
from .utils import send_code_for_user_activate

User = get_user_model()
logger = logging.getLogger(__name__)

def get_auth_response(user):
    tokens = RefreshToken.for_user(user)
    access_token = str(tokens.access_token)
    refresh_token = str(tokens)

    response = Response({
        'message': 'login successful',
        'access_token': access_token,       
        'refresh_token': refresh_token,
        'user': {
            'is_verified' : user.is_verify,
            'name': getattr(user, 'name', user.full_name),
        },
    }, status=status.HTTP_200_OK)

    response.set_cookie(
        key='access_token',
        value=access_token,
        httponly=True,
        secure=False, 
        samesite='Lax',
        max_age=60 * 60
    )

    response.set_cookie(
        key='refresh_token',
        value=refresh_token,
        httponly=True,
        secure=False, 
        samesite='Lax',
        max_age=24 * 60 * 60
    )

    return response

@api_view(['POST'])
@permission_classes([AllowAny])
def register(request):
    serializer = RegisterSerializer(data=request.data)
    
    if serializer.is_valid():
        user = serializer.save()
        
        try:
            send_code_for_user_activate(user)
        except Exception as e:
            logger.error(f"Email sending failed: {e}")
        tokens = RefreshToken.for_user(user)

        return Response(
            {"token":  str(tokens.access_token),
             "is_verify" : user.is_verify}, 
            status=status.HTTP_201_CREATED
        )
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
@permission_classes([AllowAny])
def verify_otp_code(request):
    
    serializer = VerifyOTPSerializer(data=request.data)
    
    if serializer.is_valid():
        user = serializer.validated_data['user']
        otp_object = serializer.validated_data['otp_object']
        
        if not user.is_verify:
            user.is_verify = True
            user.is_active = True
            user.save()
            
        otp_object.delete()
        return get_auth_response(user)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
@permission_classes([AllowAny])
def login_user(request):
    serializer = LoginSerializer(data=request.data)
    
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    number = serializer.validated_data['number']
    password = serializer.validated_data['password']

    user = User.objects.filter(number=number).first()

    if user and user.check_password(password):
        if not user.is_active and user.is_verify :
             return Response({'message': 'Account is not active'}, status=status.HTTP_403_FORBIDDEN)
         
        fcm_token = request.headers.get('fcm_token') or request.headers.get('FCM-Token')
        
        if fcm_token:
            user.fcm_token = fcm_token
            user.save()

        return get_auth_response(user)
    
    return Response({'message': 'Invalid email or password'}, status=status.HTTP_401_UNAUTHORIZED)



@api_view(['POST'])
@permission_classes([IsAuthenticated])
def change_password(request):
    
    serializer = ChangePasswordSerializer(data = request.data, context={'request': request})
    
    if serializer.is_valid():
        user = request.user
        new_password = serializer.validated_data['new_password']
        
        user.set_password(new_password)
        user.save()
        
        return Response(
            {"message": "Password updated successfully."}, 
            status=status.HTTP_200_OK
        )

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([AllowAny])
def forgot_password(request):
    
    serializer = ForgotPasswordSerializer(data = request.data)
    
    if serializer.is_valid():
        
        number = serializer.validated_data['number']
        user = User.objects.filter(number = number).first()
        
        try:
            send_code_for_user_activate(user)
            
        except Exception as e:
            return Response({"error": "Failed to send email"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
        return Response(
            {"message": "If an account exists with this email, an OTP has been sent."}, 
            status=status.HTTP_200_OK
        )
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        
@api_view(['POST']) 
@permission_classes([AllowAny])
def verify_pass_code(request):
    
    serializer = VerifyOTPSerializer(data = request.data)
    
    if serializer.is_valid():
        return Response(
            {"message": "code is correct enter the new password"}, 
            status=status.HTTP_200_OK
        )
        
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
    
@api_view(['POST'])
@permission_classes([AllowAny])
def reset_password_complete(request):
    
    serializer = SetNewPasswordSerializer(data = request.data)
    
    if serializer.is_valid():
        serializer.save()

        return Response(
            {"message": "sucessfull for change password "}, 
            status=status.HTTP_200_OK
        )
        
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_profile(request):
    user = request.user
    serializer = GetProfileSerializer(user)
    
    return Response(serializer.data ,status=status.HTTP_200_OK)

@api_view(['PUT', 'PATCH'])
@permission_classes([IsAuthenticated])
def update_profile(request):
    user = request.user
    
    serializer = UpdateProfileSerializer(user, data=request.data, partial=True, context={'request': request})
    
    if serializer.is_valid():
        new_number = serializer.validated_data.get('number')
        
        message = "updated sucessful"
        
        updated_user = serializer.save()

        if new_number and new_number != user.number:
            updated_user.is_verify = False
            updated_user.save()
            message = "updated number sucessful"

        user_info = UserInformationSerializer(updated_user, context={'request': request}).data
        
        return Response({
            "message": message,
            "user_information": user_info
        }, status=status.HTTP_200_OK)
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    
    