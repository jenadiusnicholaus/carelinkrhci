from django.db import models
import uuid

class User(models.Model):
    ROLE_CHOICES = [
        ('donor', 'Donor'),
        ('superadmin', 'Super Admin'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    email = models.EmailField(unique=True, null=True, blank=True)
    phone = models.CharField(max_length=32, unique=True, null=True, blank=True)
    password_hash = models.TextField()
    is_active = models.BooleanField(default=True)
    is_verified = models.BooleanField(default=False)
    roles = models.JSONField(default=list)  # Use JSONField for SQLite compatibility
    mfa_enabled = models.BooleanField(default=False)
    meta = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        indexes = [models.Index(fields=['email']),]
        verbose_name = "User"
        verbose_name_plural = "Users"

    def __str__(self):
        return self.email or str(self.id)
