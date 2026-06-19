from .views import *
from rest_framework import routers

urlpatterns = [
    
]

router = routers.SimpleRouter()
router.register('category', CategoryViewSet, basename='category')
router.register('brand', BrandViewSet, basename='brand')
router.register('fishtype', FishTypeViewSet, basename='fishtype')
router.register('product', ProductViewSet, basename='product')
router.register('supplier', SupplierViewSet, basename='supplier')
router.register('order', OrderViewSet, basename='order')
router.register('posorder', PosOrderViewSet, basename='posorder')

urlpatterns += router.urls