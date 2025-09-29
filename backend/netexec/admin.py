from django.contrib import admin
from .models import Location, Host, HostSublist, CommandExecution, CommandExecutionResult


@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "country", "region", "city", "created_at")
    search_fields = ("name", "country", "region", "city")


@admin.register(Host)
class HostAdmin(admin.ModelAdmin):
    list_display = ("id", "hostname", "ip_address", "location", "ssh_port", "is_active")
    list_filter = ("location", "is_active")
    search_fields = ("hostname", "ip_address")


@admin.register(HostSublist)
class HostSublistAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "owner", "created_at")
    search_fields = ("name",)


@admin.register(CommandExecution)
class CommandExecutionAdmin(admin.ModelAdmin):
    list_display = ("id", "requested_by", "status", "created_at", "started_at", "finished_at")
    list_filter = ("status",)
    search_fields = ("command",)


@admin.register(CommandExecutionResult)
class CommandExecutionResultAdmin(admin.ModelAdmin):
    list_display = ("id", "execution", "host", "succeeded", "exit_code")
    list_filter = ("succeeded",)

# Register your models here.
