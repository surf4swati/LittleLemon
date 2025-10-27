from django.contrib import admin
from .models import MenuItem, TableBooking

@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "price", "is_available", "created_at")
    list_filter = ("is_available",)
    search_fields = ("name", "description")

@admin.register(TableBooking)
class TableBookingAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "email", "date", "time", "party_size", "created_at")
    search_fields = ("name", "email")
    list_filter = ("date",)
