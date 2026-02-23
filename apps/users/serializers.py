from rest_framework import  serializers
from .models import  OneTimePassword
from django.contrib.auth import get_user_model
from rest_framework.exceptions import ValidationError

User = get_user_model()

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(
        write_only=True, 
        required=True, 
    )
    class Meta:
        model = User
        fields = ['full_name', 'number', 'password']

    def create(self, validated_data):
        password = validated_data.pop('password')
        
        user = User.objects.create_user(
            number=validated_data['number'],
            full_name=validated_data['full_name'],
            password=password
        )
        user.save()

        return user

class VerifyOTPSerializer(serializers.Serializer):
    
    number = serializers.CharField(max_length = 15 , required = True)
    otp = serializers.CharField(max_length = 6 , required = True )
    
    def validate(self,data):
        number = data.get('number') 
        otp = data.get ('otp')
        try:
            user = User.objects.get(number=number)
            user_otp = OneTimePassword.objects.get(user=user)
            
            if user_otp.code != otp:
                raise serializers.ValidationError({'message': 'Invalid OTP code'})
            
            if not user_otp.is_valid():
                raise serializers.ValidationError("expired code")
        
        except User.DoesNotExist:
            raise serializers.ValidationError("phone not exist")
        except OneTimePassword.DoesNotExist:
            raise serializers.ValidationError("not code exits")
        
        data['user'] = user
        data['otp_object'] = user_otp        
        return data   
        
class LoginSerializer(serializers.Serializer):
    
    number = serializers.CharField(max_length=15,write_only=True, required=True)
    password = serializers.CharField(max_length=60,write_only=True, required=True)

class ChangePasswordSerializer(serializers.Serializer):
    
    current_password = serializers.CharField(max_length=60,write_only=True, required=True)
    new_password = serializers.CharField(max_length=60,write_only=True, required=True)
    confirm_password = serializers.CharField(max_length=60,write_only=True, required=True)
    
    
    def validate_current_password(self, value):
        user = self.context['request'].user
        
        if not user.check_password(value):
            raise serializers.ValidationError("the old password not correct")
        return value
    
    def validate(self , data):
        if data['new_password'] != data['confirm_password']:
            raise serializers.ValidationError("the new password and confirm password are not correct")
        return data
    
    def save(self, **kwargs):
        user = self.context['request'].user
        user.set_password(self.validated_data['new_password'])
        user.save()
        return user

class ForgotPasswordSerializer(serializers.Serializer):
    
    
    number = serializers.CharField(max_length=15,write_only=True, required=True)
    
    
    def validate_number(self , value):
        if not User.objects.filter(number = value).exists():
            raise ValidationError("User with this email does not exist.")
        return value


class SetNewPasswordSerializer(serializers.Serializer):
    
    number = serializers.CharField(max_length=15,write_only=True, required=True)
    otp = serializers.CharField(max_length=6 , required=True)
    new_password = serializers.CharField(min_length=6, write_only=True)
    confirm_password = serializers.CharField(min_length=6, write_only=True)


    def validate(self , data):
        
        number = data.get('number')  
        otp = data.get('otp')
        
        if data['new_password'] != data['confirm_password']:
            raise serializers.ValidationError("the new password and confirm password are not correct")
    
        try:
            user = User.objects.get(number=number)
            user_otp = OneTimePassword.objects.get(user = user)
            
            self.user = user
            self.otp_object = user_otp
            
            if user_otp.code != otp:
                raise serializers.ValidationError("otp code not correct")
        except (User.DoesNotExist, OneTimePassword.DoesNotExist):
            raise serializers.ValidationError("email not found or not correct")
        
        return data

    def save(self):
        new_password = self.validated_data['new_password']

        self.user.set_password(new_password)
        self.user.save()
        self.otp_object.delete()
        
        return self.user
    
class GetProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['full_name' , 'number' , 'photo' , 'is_verify']
        
        
        
class UpdateProfileSerializer(serializers.ModelSerializer):
    number = serializers.CharField(source='phone_number', required=False)
    lat = serializers.DecimalField(source='latitude', max_digits=9, decimal_places=6, required=False)
    long = serializers.DecimalField(source='longitude', max_digits=9, decimal_places=6, required=False)
    full_name = serializers.CharField(required=False)
    address = serializers.CharField(required=False)
    photo = serializers.ImageField(required=False)
    
    class Meta:
        model = User
        fields = ['full_name', 'number', 'photo', 'address', 'lat', 'long']
        
        
    def validate_number(self, value):
        user = self.context['request'].user
        if User.objects.exclude(pk=user.pk).filter(number=value).exists():
            raise serializers.ValidationError("This number is already in use.")
        return value
    
class UserInformationSerializer(serializers.ModelSerializer):
    lat = serializers.DecimalField(source='latitude', max_digits=9, decimal_places=6)
    long = serializers.DecimalField(source='longitude', max_digits=9, decimal_places=6)

    class Meta:
        model = User
        fields = ['full_name', 'number', 'photo', 'address', 'lat', 'long', 'is_verify']