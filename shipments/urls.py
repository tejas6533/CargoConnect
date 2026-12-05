
from django.urls import path
from . import views

urlpatterns = [
    path('book/', views.book_shipment, name='book_shipment'),
]
