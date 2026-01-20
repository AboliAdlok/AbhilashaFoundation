from django.contrib import admin
from .models import Event, Volunteer, Donation, Mission, Vision

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('title', 'date', 'location', 'capacity')
    list_filter = ('date', 'location')
    search_fields = ('title', 'description')

@admin.register(Volunteer)
class VolunteerAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'email', 'skills', 'joined_date')
    list_filter = ('skills', 'joined_date')
    search_fields = ('first_name', 'last_name', 'email')

@admin.register(Donation)
class DonationAdmin(admin.ModelAdmin):
    list_display = ('donor_name', 'amount', 'donation_type', 'created_at')
    list_filter = ('donation_type', 'created_at')
    search_fields = ('donor_name', 'donor_email')
    readonly_fields = ('created_at',)

@admin.register(Mission)
class MissionAdmin(admin.ModelAdmin):
    list_display = ('title',)
    search_fields = ('title',)

@admin.register(Vision)
class VisionAdmin(admin.ModelAdmin):
    list_display = ('title',)
    search_fields = ('title',)
