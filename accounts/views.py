from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import User, Organization
from .serializers import UserSerializer, OrganizationSerializer


# =========================
# Organization ViewSet
# =========================

class OrganizationViewSet(viewsets.ModelViewSet):
    queryset = Organization.objects.all()
    serializer_class = OrganizationSerializer
    permission_classes = [IsAuthenticated]

    
    def get_queryset(self):
        user = self.request.user

        if user.organization:
            return Organization.objects.filter(
                id=user.organization.id
            )

        return Organization.objects.none()

    
    def perform_create(self, serializer):
        org = serializer.save()

        user = self.request.user
        user.organization = org
        user.save()


# =========================
# User ViewSet
# =========================

class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]

    
    def get_queryset(self):
        user = self.request.user

        if user.organization:
            return User.objects.filter(
                organization=user.organization
            )

        return User.objects.none()

    
    def perform_create(self, serializer):
        serializer.save(
            organization=self.request.user.organization
        )