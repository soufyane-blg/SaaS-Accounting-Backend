from rest_framework import serializers
from .models import Client


class ClientSerializer(serializers.ModelSerializer):
    organization = serializers.ReadOnlyField(
    source="organization.id"
    )
    class Meta :
        model = Client
        fields = "__all__"

        def validate_email(self, value):
            if "@" not in value:
                raise serializers.ValidationError("Invalid email")
            return value


        
