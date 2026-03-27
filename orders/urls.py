from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import OrderViewSet
from . import views

router = DefaultRouter()
router.register(r'', OrderViewSet, basename='order')

urlpatterns = [
  
    path('create-payment/', views.create_payment, name='create-payment'),
    path('verify-payment/', views.verify_payment, name='verify-payment'),

      path('', include(router.urls)),
]
