from rest_framework import serializers
from .models import User, Organization


class OrganizationSerializer(serializers.ModelSerializer):
    class Meta :
        model =  Organization
        fields = "__all__"

class UserSerializer(serializers.ModelSerializer):
    class Meta : 
        model = User 
        fields = ["id", "email", "username", "password", "organization"]
        extra_kwargs = {
            "password" : {"write_only": True}
        }


        def create (self, validated_date):
            user = User.objects.create_user(**validated_date)
            return user 