import random

from .models import OneTimePassword
from django.contrib.auth import get_user_model

User = get_user_model()

def generate_otp():
    return str(random.randint(100000, 999999))

def send_code_for_user_activate(user):
    otp_code = generate_otp()

    OneTimePassword.objects.update_or_create(
        user=user,
        defaults={'code': otp_code}
    )

    print(f"\nSMS TO: {user.number}")
    print(f"OTP CODE: {otp_code}\n")
    