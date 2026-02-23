from django.contrib import admin
from .models import Service, Event, EventSponsor, Banner

class SponsorInline(admin.TabularInline):
    model = EventSponsor
    extra = 1

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    inlines = [SponsorInline]
    list_display = ['name', 'date', 'end_date', 'location', 'created_at']
    search_fields = ['name', 'description']
    list_filter = ['date', 'created_at']

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_at']
    search_fields = ['name', 'description']

@admin.register(Banner)
class BannerAdmin(admin.ModelAdmin):
    list_display = ['id', 'click_url', 'created_at']
    ordering = ['-created_at']
