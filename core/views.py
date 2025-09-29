from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .forms import SSHCommandForm
import paramiko
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

@login_required
def execute_ssh(request):
    result = ''
    if request.method == 'POST':
        form = SSHCommandForm(request.POST)
        if form.is_valid():
            host = form.cleaned_data['host']
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            command = form.cleaned_data['command']

            ssh = paramiko.SSHClient()
            ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
            try:
                ssh.connect(host, username=username, password=password)
                stdin, stdout, stderr = ssh.exec_command(command)
                result = stdout.read().decode() + stderr.read().decode()
            except Exception as e:
                result = f"Error: {str(e)}"
            finally:
                ssh.close()
    else:
        form = SSHCommandForm()
    return render(request, 'core/ssh_form.html', {'form': form, 'result': result})


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def execute_ssh_api(request):
    host = request.data.get('host')
    username = request.data.get('username')
    password = request.data.get('password')
    command = request.data.get('command')

    if not all([host, username, password, command]):
        return Response({'error': 'Missing required fields'}, status=400)

    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    try:
        ssh.connect(host, username=username, password=password)
        stdin, stdout, stderr = ssh.exec_command(command)
        output = stdout.read().decode() + stderr.read().decode()
    except Exception as e:
        output = f"Error: {str(e)}"
    finally:
        ssh.close()

    return Response({'output': output})


# core/views.py
from rest_framework import viewsets, permissions
from .models import RouterList
from .serializers import RouterListSerializer

class RouterListViewSet(viewsets.ModelViewSet):
    serializer_class = RouterListSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return RouterList.objects.filter(owner=self.request.user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
