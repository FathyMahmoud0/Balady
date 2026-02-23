from django.db import models
from django.conf import settings

class ReportType(models.Model):
    name = models.CharField(max_length=255, verbose_name="نوع البلاغ")
    description = models.TextField(verbose_name="الوصف")
    icon = models.ImageField(upload_to='apps/reports/types/icons/', verbose_name="الأيقونة")

    def __str__(self):
        return self.name


class Report(models.Model):
    STATUS_CHOICES = (
        ('pending', 'قيد الانتظار'),
        ('in_progress', 'جاري العمل'),
        ('resolved', 'تم الحل'),
        ('rejected', 'مرفوض'),
    )

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='reports')
    report_type = models.ForeignKey(ReportType, on_delete=models.SET_NULL, null=True)
    
    description = models.TextField(verbose_name="الوصف")
    
    location = models.CharField(max_length=255, null=True, blank=True, verbose_name="الموقع (نصي)")
    lat = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    long = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    address = models.CharField(max_length=255, null=True, blank=True)
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name="حالة البلاغ")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاريخ الإنشاء")

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Report {self.id} - {self.user.number if hasattr(self.user, 'number') else self.user.id}"


class ReportImage(models.Model):
    report = models.ForeignKey(Report, on_delete=models.CASCADE, related_name='images')
    image = models.FileField(upload_to='apps/reports/files/', verbose_name="الصورة أو الملف")