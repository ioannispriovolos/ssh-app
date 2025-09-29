from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import LocationViewSet, HostViewSet, HostSublistViewSet, CommandExecutionViewSet


router = DefaultRouter()
router.register(r'locations', LocationViewSet, basename='location')
router.register(r'hosts', HostViewSet, basename='host')
router.register(r'sublists', HostSublistViewSet, basename='hostsublist')
router.register(r'executions', CommandExecutionViewSet, basename='commandexecution')


urlpatterns = [
    path('', include(router.urls)),
]
