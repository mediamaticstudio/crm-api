from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ServiceAreaViewSet, ClientResponseViewSet

router = DefaultRouter()
router.register(r'services', ServiceAreaViewSet)
router.register(r'responses', ClientResponseViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
