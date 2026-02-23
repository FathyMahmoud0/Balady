from django.contrib.auth.models import AbstractUser , BaseUserManager
from django.db import models

from django.conf import settings
from django.utils import timezone
import datetime


class CustomUserManager(BaseUserManager):
    def create_user(self, number, password=None, **extra_fields):
        if not number:
            raise ValueError('The Phone Number field must be set')
        user = self.model(number=number, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, number, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)

        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser must have is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser=True.')

        return self.create_user(number, password, **extra_fields)
class User(AbstractUser):
    
    username = None 
    full_name = models.CharField(max_length=255)
    number = models.CharField(max_length=15, unique=True) 
    address = models.CharField(max_length=255, blank=True, null=True)
    photo = models.ImageField(upload_to='apps/users/photos', blank=True, null=True)
    fcm_token = models.TextField(blank=True, null=True) 
    is_verify = models.BooleanField(default=False) 
    lang = models.CharField(max_length=10, default='ar')
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    
    
    objects = CustomUserManager()

    USERNAME_FIELD = 'number'
    REQUIRED_FIELDS = ['full_name']

    def __str__(self):
        return self.number
    
class OneTimePassword(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='otp_record')
    code = models.CharField(max_length=6)
    created_at = models.DateTimeField(auto_now=True)
    
    
    def __str__(self):
        return self.code
    
    def is_valid(self):
        diff = timezone.now() - self.created_at
        return diff.seconds < 600
    