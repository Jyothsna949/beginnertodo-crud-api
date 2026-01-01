# beginnertodo/users/views.py
from django.contrib.auth import get_user_model
from django.shortcuts import get_object_or_404, render

User = get_user_model()


def user_detail_view(request, username):
    user = get_object_or_404(User, username=username)
    return render(request, "users/user_detail.html", {"user": user})
