from django.urls import path

from .views import (
    CarBrandListCreateAPIView,
    CarBrandDetailAPIView,
    CarListCreateAPIView,
    CarDetailAPIView,
    CommentAPIView,
    CommentDetailAPIView,
)


urlpatterns = [
    path('brands/', CarBrandListCreateAPIView.as_view()),
    path('brands/<int:pk>/', CarBrandDetailAPIView.as_view()),

    path('cars/', CarListCreateAPIView.as_view()),
    path('cars/<int:pk>/', CarDetailAPIView.as_view()),
    path('cars/brand/<int:brand_id>/', CarDetailAPIView.as_view()),

    path('cars/<int:car_id>/comments/', CommentAPIView.as_view()),
    path('cars/<int:car_id>/comments/<int:pk>/', CommentDetailAPIView.as_view()),
]