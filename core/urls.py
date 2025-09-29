from django.urls import path
from .views import execute_ssh_api

from django.urls import include
from rest_framework.routers import DefaultRouter
from .views import RouterListViewSet


router = DefaultRouter()
router.register(r'router-lists', RouterListViewSet, basename="routerlist")

urlpatterns = [
    path('ssh/', execute_ssh_api, name='execute_ssh_api'),
    path('api/', include(router.urls)),
]

