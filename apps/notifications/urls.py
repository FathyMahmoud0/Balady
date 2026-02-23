from django.urls import path
from .views import NotificationListView , MarkNotificationsAsReadView , UnreadNotificationCountView

urlpatterns = [
    path('get_notifications/', NotificationListView.as_view(), name='get_notifications'),
    path('mark-read/', MarkNotificationsAsReadView.as_view(), name='mark_notifications_read'),
    path('unread-count/', UnreadNotificationCountView.as_view(), name='unread_notifications_count'),
]