from django.contrib import admin

from core.permissions import is_admin_user


def _admin_has_permission(request):
    return is_admin_user(request.user)


admin.site.has_permission = _admin_has_permission
