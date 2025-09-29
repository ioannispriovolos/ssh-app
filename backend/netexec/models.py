from django.db import models
from django.contrib.auth import get_user_model


User = get_user_model()


class Location(models.Model):
    name = models.CharField(max_length=128, unique=True)
    country = models.CharField(max_length=64, blank=True, default='')
    region = models.CharField(max_length=64, blank=True, default='')
    city = models.CharField(max_length=64, blank=True, default='')

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return self.name


class Host(models.Model):
    hostname = models.CharField(max_length=255)
    ip_address = models.GenericIPAddressField(protocol='IPv4')
    location = models.ForeignKey(Location, on_delete=models.CASCADE, related_name='hosts')
    ssh_port = models.PositiveIntegerField(default=22)
    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('ip_address', 'ssh_port')

    def __str__(self) -> str:
        return f"{self.hostname} ({self.ip_address})"


class HostSublist(models.Model):
    name = models.CharField(max_length=128)
    description = models.TextField(blank=True, default='')
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='host_sublists')
    hosts = models.ManyToManyField(Host, related_name='sublists', blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('name', 'owner')

    def __str__(self) -> str:
        return f"{self.name} (owner={self.owner_id})"


class CommandExecution(models.Model):
    COMMAND_STATUS_CHOICES = [
        ('queued', 'Queued'),
        ('running', 'Running'),
        ('success', 'Success'),
        ('failed', 'Failed'),
    ]

    requested_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='command_executions')
    target_hosts = models.ManyToManyField(Host, related_name='command_executions')
    command = models.TextField()
    status = models.CharField(max_length=16, choices=COMMAND_STATUS_CHOICES, default='queued')
    result_summary = models.TextField(blank=True, default='')

    created_at = models.DateTimeField(auto_now_add=True)
    started_at = models.DateTimeField(null=True, blank=True)
    finished_at = models.DateTimeField(null=True, blank=True)

    def __str__(self) -> str:
        return f"Exec {self.id} by {self.requested_by_id} status={self.status}"


class CommandExecutionResult(models.Model):
    execution = models.ForeignKey(CommandExecution, on_delete=models.CASCADE, related_name='results')
    host = models.ForeignKey(Host, on_delete=models.CASCADE, related_name='execution_results')
    exit_code = models.IntegerField(null=True, blank=True)
    stdout = models.TextField(blank=True, default='')
    stderr = models.TextField(blank=True, default='')
    succeeded = models.BooleanField(default=False)

    started_at = models.DateTimeField(null=True, blank=True)
    finished_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        unique_together = ('execution', 'host')

    def __str__(self) -> str:
        return f"ExecResult exec={self.execution_id} host={self.host_id} ok={self.succeeded}"


# Create your models here.
