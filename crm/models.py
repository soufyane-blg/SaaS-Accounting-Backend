from django.db import models
from accounts.models import Organization


class Client(models.Model):
    name = models.CharField(max_length=50)
    email = models.EmailField()
    address = models.TextField(blank=True, null=True)

    organization = models.ForeignKey(
        Organization,
        on_delete=models.CASCADE,
        related_name="clients"
    )

    def __str__(self):
        return self.name
