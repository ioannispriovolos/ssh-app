from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class RouterList(models.Model):
    name = models.CharField(max_length=100)
    hosts = models.JSONField()  # store list of IPs as JSON
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="router_lists")

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name