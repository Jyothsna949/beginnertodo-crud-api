# beginnertodo/users/urls.py
from django.urls import path
from .views import user_detail_view

app_name = "users"

urlpatterns = [
    path("<str:username>/", user_detail_view, name="detail"),
]
