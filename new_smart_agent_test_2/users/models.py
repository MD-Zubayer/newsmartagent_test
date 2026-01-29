
from typing import ClassVar
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.db.models import CharField
from django.db.models import EmailField
from django.urls import reverse
from django.utils.translation import gettext_lazy as _

from .managers import UserManager


class User(AbstractUser):
    """
    Default custom user model for new smart agent test 2.
    If adding fields that need to be filled at user signup,
    check forms.SignupForm and forms.SocialSignupForms accordingly.
    """
    ID_TYPE_CHOICES = (
        ('agent', 'Agent ID'),
        ('user', 'User ID'),
    )

    CREATED_BY_CHOICES = (
        ('self', 'Self'),
        ('agent', 'agent'),
    )
    # First and last name do not cover name patterns around the globe
    name = models.CharField(_("Name of User"), blank=True, max_length=255)
    phone_number = models.CharField("Phone Number", blank=True, max_length=20)
    id_type = models.CharField("ID Type", max_length=20, choices=ID_TYPE_CHOICES, blank=True)

    first_name = None  # type: ignore[assignment]
    last_name = None  # type: ignore[assignment]
    email = models.EmailField(_("email address"), unique=True)
    division = models.CharField(
        _("Division"),
        max_length=100,
        blank=True,
    )
    district = models.CharField(
        _("District"),
        max_length=100,
        blank=True,
    )
    upazila = models.CharField(
        _("Upazila"),
        max_length=100,
        blank=True,
    )

    created_by = models.CharField(
        _("Created By"),
        max_length=20,
        choices=CREATED_BY_CHOICES,
        blank=True,
    ) 
    gender = models.CharField(
        max_length=10, 
        choices=[('M', 'Male'), ('F', 'Female'), ('O', 'Other')], 
        blank=True
    )
    username = None  # type: ignore[assignment]
    created_at = models.DateTimeField(auto_now_add=True)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    objects: ClassVar[UserManager] = UserManager()

    def get_absolute_url(self) -> str:
        """Get URL for user's detail view.

        Returns:
            str: URL for user detail.

        """
        return reverse("users:detail", kwargs={"pk": self.id})
