from rest_framework import serializers
from .models import Product, Expense


class ProductSerializer(serializers.ModelSerializer):
    organization = serializers.ReadOnlyField(source="organization.id")

    class Meta:
        model = Product
        fields = "__all__"


class ExpenseSerializer(serializers.ModelSerializer):
    organization = serializers.ReadOnlyField(source="organization.id")

    class Meta:
        model = Expense
        fields = "__all__"