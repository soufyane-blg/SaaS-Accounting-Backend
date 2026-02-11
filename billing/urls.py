from rest_framework.routers import DefaultRouter
from .views import (
    InvoiceViewSet,
    InvoiceItemViewSet,
    PaymentViewSet,
)

router = DefaultRouter()
router.register("invoices", InvoiceViewSet)
router.register("items", InvoiceItemViewSet)
router.register("payments", PaymentViewSet)

urlpatterns = router.urls