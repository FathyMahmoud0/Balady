from django.db import models

from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class Notification(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    title = models.CharField(max_length=255)
    sub_title = models.TextField(blank=True, null=True)
    type = models.CharField(max_length=50, blank=True, null=True)
    icon = models.CharField(max_length=255, blank=True, null=True)
    click_url = models.URLField(blank=True, null=True)
    date = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['-date']

    def __str__(self):
        return f"{self.user.number} - {self.title}"