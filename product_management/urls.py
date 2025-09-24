from django.urls import path, include
from rest_framework.authtoken.views import obtain_auth_token
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'products', views.ProductViewSet, basename='product')

urlpatterns = [
    path('', include(router.urls)),
    path('products/<int:product_id>/reviews/', views.ReviewViewSet.as_view({'get':'list', 'post': 'create'})),
    path('products/<int:product_id>/reviews/<int:review_id>/', views.ReviewViewSet.as_view({'get': 'retrieve', 'put': 'update', 'patch': 'partial_update', 'delete': 'destroy'})),
    path('products/<int:product_id>/reviews/<int:review_id>/like/', views.ReviewViewSet.as_view({'post':'like'})),

    # Auth
    path('api-auth/', include('rest_framework.urls', namespace='rest_framework')),
    path('api-token-auth/', obtain_auth_token, name='api_token_auth'),
]
