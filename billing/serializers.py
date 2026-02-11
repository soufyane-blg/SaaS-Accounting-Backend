from rest_framework import serializers
from .models import Invoice, InvoiceItem, Payment


class InvoiceSerializer(serializers.ModelSerializer):
    organization = serializers.ReadOnlyField(source="organization.id")

    class Meta:
        model = Invoice
        fields = "__all__"


class InvoiceItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = InvoiceItem
        fields = "__all__"


class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = "__all__"