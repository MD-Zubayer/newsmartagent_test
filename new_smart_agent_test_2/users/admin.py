from allauth.account.decorators import secure_admin_login
from django.conf import settings
from django.contrib import admin
from django.contrib.auth import admin as auth_admin
from django.utils.translation import gettext_lazy as _

from .forms import UserAdminChangeForm, UserAdminCreationForm
from .models import User

# Force Django Admin to use allauth login if enabled
if settings.DJANGO_ADMIN_FORCE_ALLAUTH:
    admin.autodiscover()
    admin.site.login = secure_admin_login(admin.site.login)  # type: ignore[method-assign]


@admin.register(User)
class UserAdmin(auth_admin.UserAdmin):
    form = UserAdminChangeForm
    add_form = UserAdminCreationForm

    # Edit view fieldsets
    fieldsets = (
        (None, {"fields": ("email", "password")}),
        (_("Personal info"), {"fields": ("name", "phone_number", "gender")}),
        (_("Address info"), {"fields": ("division", "district", "upazila")}),
        (_("Agent info"), {"fields": ("id_type", "created_by")}),
        (_("Permissions"), {
            "fields": (
                "is_active",
                "is_staff",
                "is_superuser",
                "groups",
                "user_permissions",
            ),
        }),
        (_("Important dates"), {"fields": ("last_login", "date_joined", "created_at")}),
    )

    # Fields when adding a new user from admin
    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": (
                    "email",
                    "password1",
                    "password2",
                    "name",
                    "phone_number",
                    "gender",
                    "division",
                    "district",
                    "upazila",
                    "id_type",
                    "created_by",
                ),
            },
        ),
    )

    # List display in user list
    list_display = ["email", "name", "phone_number", "division", "is_superuser", "is_staff", "id_type", "created_by", "created_at"]

    # Searchable fields
    search_fields = ["email", "name", "phone_number", "division", "district"]

    # Ordering in admin list
    ordering = ["id"]
    # filter horizontal

    # Readonly fields
    readonly_fields = ["created_at", "last_login", "date_joined"]
