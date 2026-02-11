from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import OrganizationViewSet, UserViewSet


router = DefaultRouter()
router.register("organizations", OrganizationViewSet,)
router.register("users", UserViewSet)


urlpatterns = [
    path("", include(router.urls)),
]