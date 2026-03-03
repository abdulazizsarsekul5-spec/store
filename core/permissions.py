from __future__ import annotations

from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied


def is_admin_user(user) -> bool:
    if not user or not user.is_authenticated:
        return False
    if not user.is_active:
        return False
    if user.is_superuser:
        return True
    return user.groups.filter(name="admin").exists()


def is_manager_user(user) -> bool:
    if not user or not user.is_authenticated:
        return False
    if not user.is_active:
        return False
    if is_admin_user(user):
        return True
    if user.is_staff:
        return True
    return user.groups.filter(name="manager").exists()


def admin_required(view_func):
    @login_required
    def _wrapped(request, *args, **kwargs):
        if not is_admin_user(request.user):
            raise PermissionDenied
        return view_func(request, *args, **kwargs)

    return _wrapped


def manager_required(view_func):
    @login_required
    def _wrapped(request, *args, **kwargs):
        if not is_manager_user(request.user):
            raise PermissionDenied
        return view_func(request, *args, **kwargs)

    return _wrapped
