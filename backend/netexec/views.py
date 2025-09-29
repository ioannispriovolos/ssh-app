from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db import transaction

from .models import Location, Host, HostSublist, CommandExecution
from .serializers import (
    LocationSerializer,
    HostSerializer,
    HostSublistSerializer,
    CommandExecutionSerializer,
)


class IsOwnerOrReadOnly(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        owner = getattr(obj, 'owner', None)
        return owner == request.user


class LocationViewSet(viewsets.ModelViewSet):
    queryset = Location.objects.all().order_by('name')
    serializer_class = LocationSerializer
    permission_classes = [permissions.IsAuthenticated]
    filterset_fields = ['name', 'country', 'region', 'city']
    search_fields = ['name', 'country', 'region', 'city']


class HostViewSet(viewsets.ModelViewSet):
    queryset = Host.objects.all().select_related('location').order_by('hostname')
    serializer_class = HostSerializer
    permission_classes = [permissions.IsAuthenticated]
    filterset_fields = ['location', 'ip_address', 'is_active']
    search_fields = ['hostname', 'ip_address']


class HostSublistViewSet(viewsets.ModelViewSet):
    serializer_class = HostSublistSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwnerOrReadOnly]

    def get_queryset(self):
        return HostSublist.objects.filter(owner=self.request.user).prefetch_related('hosts').order_by('name')

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class CommandExecutionViewSet(viewsets.ModelViewSet):
    serializer_class = CommandExecutionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return CommandExecution.objects.filter(requested_by=self.request.user).order_by('-created_at').prefetch_related('target_hosts', 'results')

    @transaction.atomic
    def perform_create(self, serializer):
        execution = serializer.save(requested_by=self.request.user)
        # The actual SSH execution will be queued via Celery task later
        return execution

    @action(detail=True, methods=['post'])
    def retry(self, request, pk=None):
        execution = self.get_object()
        # Placeholder for retry queueing
        return Response({'status': 'queued'})

# Create your views here.
