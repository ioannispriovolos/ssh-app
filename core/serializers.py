# core/serializers.py
from rest_framework import serializers
from .models import RouterList

class RouterListSerializer(serializers.ModelSerializer):
    class Meta:
        model = RouterList
        fields = ['id', 'name', 'hosts', 'created_at']
