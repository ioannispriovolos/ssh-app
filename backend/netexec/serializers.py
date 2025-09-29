from rest_framework import serializers
from .models import Location, Host, HostSublist, CommandExecution, CommandExecutionResult


class LocationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Location
        fields = ['id', 'name', 'country', 'region', 'city', 'created_at', 'updated_at']


class HostSerializer(serializers.ModelSerializer):
    location = LocationSerializer(read_only=True)
    location_id = serializers.PrimaryKeyRelatedField(queryset=Location.objects.all(), source='location', write_only=True)

    class Meta:
        model = Host
        fields = ['id', 'hostname', 'ip_address', 'ssh_port', 'is_active', 'location', 'location_id', 'created_at', 'updated_at']


class HostSublistSerializer(serializers.ModelSerializer):
    hosts = serializers.PrimaryKeyRelatedField(many=True, queryset=Host.objects.all())

    class Meta:
        model = HostSublist
        fields = ['id', 'name', 'description', 'owner', 'hosts', 'created_at', 'updated_at']
        read_only_fields = ['owner']


class CommandExecutionResultSerializer(serializers.ModelSerializer):
    class Meta:
        model = CommandExecutionResult
        fields = ['id', 'host', 'exit_code', 'stdout', 'stderr', 'succeeded', 'started_at', 'finished_at']


class CommandExecutionSerializer(serializers.ModelSerializer):
    target_hosts = serializers.PrimaryKeyRelatedField(many=True, queryset=Host.objects.all())
    results = CommandExecutionResultSerializer(many=True, read_only=True)

    class Meta:
        model = CommandExecution
        fields = ['id', 'requested_by', 'target_hosts', 'command', 'status', 'result_summary', 'created_at', 'started_at', 'finished_at', 'results']
        read_only_fields = ['requested_by', 'status', 'result_summary', 'created_at', 'started_at', 'finished_at']
