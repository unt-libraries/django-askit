import uuid

from django.conf import settings
from django.db import models


class Thread(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name='+')
    created = models.DateTimeField(auto_now_add=True)


class Message(models.Model):
    USER = 'u'
    SYSTEM = 's'
    ROLE_CHOICES = {
        USER: 'user',
        SYSTEM: 'system',
    }
    thread = models.ForeignKey(
        Thread,
        on_delete=models.CASCADE,
        related_name='messages')
    role = models.CharField(max_length=1, choices=ROLE_CHOICES)
    content = models.TextField()
    created = models.DateTimeField(auto_now_add=True)
