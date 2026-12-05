
from django.shortcuts import render
from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required
from django.utils import timezone

from shipments.models import Shipment

import calendar

User = get_user_model()


def home(request):
    return render(request, 'home.html')


def product_categories(request):
    return render(request, 'product_categories.html')


def electronics_products(request):
    return render(request, 'electronics_products.html')


@login_required(login_url='login')
def admin_dashboard(request):

    total_shipments = Shipment.objects.count()

    delivered_shipments = Shipment.objects.filter(
        status='Delivered'
    ).count()

    pending_shipments = total_shipments - delivered_shipments

    total_customers = User.objects.filter(
        is_staff=False
    ).count()

    current_year = timezone.now().year

    chart_labels = []
    chart_data = []

    for month in range(1, 13):

        month_count = Shipment.objects.filter(
            shipment_date__year=current_year,
            shipment_date__month=month
        ).count()

        chart_labels.append(calendar.month_abbr[month])
        chart_data.append(month_count)

    recent_shipments = Shipment.objects.select_related(
        'customer'
    ).order_by('-created_at')[:10]

    context = {
        'total_shipments': total_shipments,
        'delivered_shipments': delivered_shipments,
        'pending_shipments': pending_shipments,
        'total_customers': total_customers,
        'chart_labels': chart_labels,
        'chart_data': chart_data,
        'recent_shipments': recent_shipments,
    }

    return render(request, 'admin_dashboard.html', context)


def category_products(request, category):

    products = {
        'documents': {
            'title': 'Documents',
            'description': 'Secure transportation for important documents and business papers.',
            'cargo_type': 'Documents',
            'items': [
                {
                    'name': 'Business Documents',
                    'tag': 'BUSINESS',
                    'description': 'Shipping for business files, office records and important papers.',
                    'image': 'https://images.unsplash.com/photo-1455390582262-044cdead277a?w=800',
                },
                {
                    'name': 'Legal Papers',
                    'tag': 'LEGAL',
                    'description': 'Transportation for legal documents and official paperwork.',
                    'image': 'https://images.unsplash.com/photo-1505664194779-8beaceb93744?w=800',
                },
                {
                    'name': 'Certificates',
                    'tag': 'CERTIFICATES',
                    'description': 'Delivery of educational certificates and important records.',
                    'image': 'https://images.unsplash.com/photo-1589330694653-ded6df03f754?w=800',
                },
                {
                    'name': 'Office Files',
                    'tag': 'OFFICE',
                    'description': 'Shipping for office files, folders and company documents.',
                    'image': 'https://images.unsplash.com/photo-1456324504439-367cee3b3c32?w=800',
                },
            ],
        },

        'furniture': {
            'title': 'Furniture',
            'description': 'Reliable transportation for home and office furniture.',
            'cargo_type': 'Furniture',
            'items': [
                {
                    'name': 'Sofas',
                    'tag': 'LIVING ROOM',
                    'description': 'Transportation for sofas and living room furniture.',
                    'image': 'https://images.unsplash.com/photo-1555041469-a586c61ea9bc?w=800',
                },
                {
                    'name': 'Beds',
                    'tag': 'BEDROOM',
                    'description': 'Shipping for beds, bed frames and bedroom furniture.',
                    'image': 'https://images.unsplash.com/photo-1505693416388-ac5ce068fe85?w=800',
                },
                {
                    'name': 'Tables',
                    'tag': 'TABLES',
                    'description': 'Delivery for dining tables, office tables and desks.',
                    'image': 'https://images.unsplash.com/photo-1499933374294-4584851497cc?w=800',
                },
                {
                    'name': 'Chairs',
                    'tag': 'SEATING',
                    'description': 'Transportation for office chairs and home seating.',
                    'image': 'https://images.unsplash.com/photo-1503602642458-232111445657?w=800',
                },
                {
                    'name': 'Wardrobes',
                    'tag': 'STORAGE',
                    'description': 'Shipping for wardrobes, cabinets and storage furniture.',
                    'image': 'https://images.unsplash.com/photo-1595428774223-ef52624120d2?w=800',
                },
            ],
        },

        'clothing': {
            'title': 'Clothing',
            'description': 'Transportation solutions for garments and textile products.',
            'cargo_type': 'Clothing',
            'items': [
                {
                    'name': 'Shirts',
                    'tag': 'MENSWEAR',
                    'description': 'Shipping for formal shirts, casual shirts and collections.',
                    'image': 'https://images.unsplash.com/photo-1596755094514-f87e34085b2c?w=800',
                },
                {
                    'name': 'Jeans',
                    'tag': 'DENIM',
                    'description': 'Delivery for jeans, denim products and trousers.',
                    'image': 'https://images.unsplash.com/photo-1542272604-787c3835535d?w=800',
                },
                {
                    'name': 'Dresses',
                    'tag': 'FASHION',
                    'description': 'Transportation for dresses and fashion garments.',
                    'image': 'https://images.unsplash.com/photo-1539008835657-9e8e9680c956?w=800',
                },
                {
                    'name': 'Jackets',
                    'tag': 'OUTERWEAR',
                    'description': 'Shipping for jackets, coats and winter clothing.',
                    'image': 'https://images.unsplash.com/photo-1551028719-00167b16eac5?w=800',
                },
                {
                    'name': 'Textile Materials',
                    'tag': 'TEXTILES',
                    'description': 'Transportation for fabrics, materials and textile rolls.',
                    'image': 'https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=800',
                },
            ],
        },

        'food-items': {
            'title': 'Food Items',
            'description': 'Transportation for packaged food and grocery products.',
            'cargo_type': 'Food Items',
            'items': [
                {
                    'name': 'Packaged Food',
                    'tag': 'PACKAGED',
                    'description': 'Shipping for sealed and packaged food products.',
                    'image': 'https://images.unsplash.com/photo-1606787366850-de6330128bfc?w=800',
                },
                {
                    'name': 'Fresh Groceries',
                    'tag': 'GROCERIES',
                    'description': 'Transportation for grocery and food supplies.',
                    'image': 'https://images.unsplash.com/photo-1542838132-92c53300491e?w=800',
                },
                {
                    'name': 'Dry Fruits',
                    'tag': 'DRY FRUITS',
                    'description': 'Delivery for packaged nuts and dry fruit products.',
                    'image': 'https://images.unsplash.com/photo-1608797178974-15b35a64ede9?w=800',
                },
                {
                    'name': 'Beverages',
                    'tag': 'BEVERAGES',
                    'description': 'Shipping for packaged drinks and beverage products.',
                    'image': 'https://images.unsplash.com/photo-1544145945-f90425340c7e?w=800',
                },
            ],
        },

        'other': {
            'title': 'Other Cargo',
            'description': 'Flexible shipping solutions for different types of goods.',
            'cargo_type': 'Other',
            'items': [
                {
                    'name': 'Industrial Goods',
                    'tag': 'INDUSTRIAL',
                    'description': 'Transportation for industrial supplies and equipment.',
                    'image': 'https://images.unsplash.com/photo-1581091226825-a6a2a5aee158?w=800',
                },
                {
                    'name': 'Sports Equipment',
                    'tag': 'SPORTS',
                    'description': 'Shipping for sports gear and fitness equipment.',
                    'image': 'https://images.unsplash.com/photo-1517836357463-d25dfeac3438?w=800',
                },
                {
                    'name': 'Toys',
                    'tag': 'TOYS',
                    'description': 'Delivery for toys, games and recreational products.',
                    'image': 'https://images.unsplash.com/photo-1558877385-81a1c7e67d72?w=800',
                },
                {
                    'name': 'General Goods',
                    'tag': 'GENERAL',
                    'description': 'Transportation for miscellaneous goods and supplies.',
                    'image': 'https://images.unsplash.com/photo-1586528116311-ad8dd3c8310d?w=800',
                },
            ],
        },
    }

    category_data = products.get(category)

    if category_data is None:
        from django.http import Http404
        raise Http404("Product category not found")

    return render(
        request,
        'category_products.html',
        {'category_data': category_data}
    )
