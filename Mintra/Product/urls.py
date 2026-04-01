from django.urls import path
from .views import Product,ProductDetails

urlpatterns=[
    path("show/",Product.as_view()),
    path('show/<pk>/',ProductDetails.as_view())
]