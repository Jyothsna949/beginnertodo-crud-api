
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TodoViewSet

# Create a router
router = DefaultRouter()

# Register the TodoViewSet with the router
router.register(r'todos', TodoViewSet, basename='todo')

# Include the router URLs in the app's URL patterns
urlpatterns = [
    path('', include(router.urls)),
]
