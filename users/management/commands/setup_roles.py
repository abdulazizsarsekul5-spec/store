from __future__ import annotations

from django.contrib.auth.models import Group, Permission
from django.core.management.base import BaseCommand


MANAGER_PERMISSION_CODENAMES = [
    "view_product",
    "add_product",
    "change_product",
    "delete_product",
    "view_brand",
    "add_brand",
    "change_brand",
    "delete_brand",
    "view_category",
    "add_category",
    "change_category",
    "delete_category",
    "view_order",
    "change_order",
    "view_productreview",
    "change_productreview",
]


class Command(BaseCommand):
    help = "Create default roles: customer, manager, admin."

    def handle(self, *args, **options):
        customer_group, _ = Group.objects.get_or_create(name="customer")
        manager_group, _ = Group.objects.get_or_create(name="manager")
        admin_group, _ = Group.objects.get_or_create(name="admin")

        manager_permissions = Permission.objects.filter(
            codename__in=MANAGER_PERMISSION_CODENAMES
        )
        manager_group.permissions.set(manager_permissions)

        admin_permissions = Permission.objects.filter(codename__in=MANAGER_PERMISSION_CODENAMES)
        admin_group.permissions.set(admin_permissions)

        self.stdout.write(
            self.style.SUCCESS(
                "Roles ready: customer, manager, admin (permissions assigned)."
            )
        )

