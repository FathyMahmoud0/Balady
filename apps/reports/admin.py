from django.contrib import admin
from .models import ReportType, Report, ReportImage

class ReportImageInline(admin.TabularInline):
    model = ReportImage
    extra = 1

@admin.register(ReportType)
class ReportTypeAdmin(admin.ModelAdmin):
    list_display = ['name']

@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    inlines = [ReportImageInline]
    list_display = ['id', 'user', 'report_type', 'status', 'created_at']
    list_filter = ['status', 'report_type', 'created_at']
