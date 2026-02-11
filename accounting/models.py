from django.db import models
from accounts.models import Organization

class Product(models.Model):

    name = models.CharField(max_length=100)

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    tax_rate = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=0
    )

    organization = models.ForeignKey(
        Organization,
        on_delete=models.CASCADE,
        related_name="products"
    )

    def __str__(self):
        return self.name
    

class Expense(models.Model):

    category = models.CharField(max_length=100)

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    organization = models.ForeignKey(
        Organization,
        on_delete=models.CASCADE,
        related_name="expenses"
    )

    date = models.DateField()

    def __str__(self):
        return self.category