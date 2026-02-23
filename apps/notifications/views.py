from django.shortcuts import render

from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.pagination import PageNumberPagination
from .models import Notification
from .serializers import NotificationSerializer , MarkNotificationsReadSerializer

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status


class StandardPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'

class NotificationListView(generics.ListAPIView):
    serializer_class = NotificationSerializer
    permission_classes = [IsAuthenticated]
    pagination_class = StandardPagination

    def get_queryset(self):
        return Notification.objects.filter(user=self.request.user).order_by('-date')


class MarkNotificationsAsReadView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, *args, **kwargs):
        serializer = MarkNotificationsReadSerializer(data=request.data)
        
        if serializer.is_valid():
            notification_ids = serializer.validated_data['notification_list_id']
            
            updated_count = Notification.objects.filter(
                id__in=notification_ids,
                user=request.user
            ).update(is_read=True)
            
            return Response(
                {
                    "message": "تم تحديد الإشعارات كمقروءة بنجاح",
                    "updated_count": updated_count
                }, 
                status=status.HTTP_200_OK
            )
            
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class UnreadNotificationCountView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, *args, **kwargs):
        count = Notification.objects.filter(
            user=request.user,
            is_read=False
        ).count()
        
        return Response(
            {"unread_notifications_count": count}, 
            status=status.HTTP_200_OK
        )