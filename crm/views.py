from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .permissions import IsOrganizationMember
from .serializers import ClientSerializer
from .models import Client


class ClientViewSet(viewsets.ModelViewSet):
    queryset = Client.objects.all()
    serializer_class = ClientSerializer
    permission_classes = [IsAuthenticated, IsOrganizationMember]

    def get_queryset(self):
        user = self.request.user

        if user.organization:
            return Client.objects.filter(
                organization=user.organization
            )

        return Client.objects.none()

    def perform_create(self, serializer):
        serializer.save(
            organization=self.request.user.organization
        )