from django.contrib import admin
from django.urls import path , include
from . import views
urlpatterns = [
    path('register/' , views.register , name = 'register' ),
    path('verify_otp_code/' , views.verify_otp_code, name ='verify_otp_code'),
    path('login/', views.login_user, name='login'),
    path('change_password/', views.change_password, name='change_password'),
    path('forgot_password/', views.forgot_password, name='forgot_password'),
    path('verifyotp_password/', views.verify_pass_code, name='verifyotp'),
    path('reset_password/', views.reset_password_complete, name='reset_password'),
    path('get_profile/', views.get_profile, name='get_profile'),
    path('update_profile/', views.update_profile, name='update_profile'),



]
