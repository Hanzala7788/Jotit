from email.policy import default
from pyexpat import model
from time import timezone
import uuid
from django.conf import settings
from django.db import models
from apps.users.models import User


class BaseModel(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name="%(class)s_created",
    )
    updated_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name="%(class)s_updated",
    )
    is_archived = models.BooleanField(default=False)

    class Meta:
        abstract = True
        ordering = ["-created_at"]

    def archive(self, user):
        self.is_archived = True
        self.updated_by = user
        self.save()

    def unarchive(self, user):
        self.is_archived = False
        self.updated_by = user
        self.save()


class Note(BaseModel):
    title = models.CharField(max_length=225)
    content = models.TextField()

    def __str__(self):
        return self.title
