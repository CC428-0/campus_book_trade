from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'books', views.BookViewSet)  # 自动生成CRUD路由

urlpatterns = [
    path('', include(router.urls)),
]