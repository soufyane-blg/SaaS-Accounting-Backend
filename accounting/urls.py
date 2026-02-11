from rest_framework.routers import DefaultRouter
from .views import ProductViewSet, ExpenseViewSet

router = DefaultRouter()
router.register("products", ProductViewSet)
router.register("expenses", ExpenseViewSet)

urlpatterns = router.urls