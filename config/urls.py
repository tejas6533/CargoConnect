from django.contrib import admin
from django.urls import path, include
from dashboard import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', views.home, name='home'),

    path('', include('accounts.urls')),

    path('shipments/', include('shipments.urls')),

    path('track/', include('tracking.urls')),

    path('products/', views.product_categories, name='product_categories'),

    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),

    path('products/electronics/', views.electronics_products, name='electronics_products'),


    path('products/documents/', views.category_products, {'category': 'documents'}, name='documents_products'),

    path('products/furniture/', views.category_products, {'category': 'furniture'}, name='furniture_products'),

    path('products/clothing/', views.category_products, {'category': 'clothing'}, name='clothing_products'),

    path('products/food-items/', views.category_products, {'category': 'food-items'}, name='food_products'),

    path('products/other/', views.category_products, {'category': 'other'}, name='other_products'),

]