from rest_framework import serializers
from .models import Notification

class NotificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notification
        fields = ['title', 'sub_title', 'type', 'icon', 'click_url', 'date', 'is_read']
        

class MarkNotificationsReadSerializer(serializers.Serializer):
    notification_list_id = serializers.ListField(
        child=serializers.IntegerField(),
        allow_empty=False,
        error_messages={
            'empty': 'يجب إرسال رقم إشعار واحد على الأقل.'
        }
    )