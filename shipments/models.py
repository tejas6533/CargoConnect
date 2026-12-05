
from django.db import models
from django.contrib.auth.models import User
import uuid


def generate_tracking_id():
    return uuid.uuid4().hex[:12].upper()


class Shipment(models.Model):

    CARGO_TYPES = [
        ('Documents', 'Documents'),
        ('Electronics', 'Electronics'),
        ('Furniture', 'Furniture'),
        ('Clothing', 'Clothing'),
        ('Food Items', 'Food Items'),
        ('Other', 'Other'),
    ]

    UNIT_CHOICES = [
        ('Pieces', 'Pieces'),
        ('Boxes', 'Boxes'),
        ('KG', 'Kilograms (KG)'),
        ('Sets', 'Sets'),
    ]

    TRANSPORT_CHOICES = [
        ('Road', 'Road Transport'),
        ('Air', 'Air Transport'),
        ('Sea', 'Sea Transport'),
    ]

    STATUS_CHOICES = [
        ('Booked', 'Booked'),
        ('Picked Up', 'Picked Up'),
        ('In Transit', 'In Transit'),
        ('Out for Delivery', 'Out for Delivery'),
        ('Delivered', 'Delivered'),
    ]

    customer = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    tracking_id = models.CharField(
        max_length=20,
        unique=True,
        default=generate_tracking_id
    )

    sender_name = models.CharField(max_length=100)
    sender_phone = models.CharField(max_length=15)
    sender_address = models.TextField()

    receiver_name = models.CharField(max_length=100)
    receiver_phone = models.CharField(max_length=15)
    receiver_address = models.TextField()

    cargo_type = models.CharField(
        max_length=50,
        choices=CARGO_TYPES
    )

    product_name = models.CharField(
        max_length=100,
        blank=True,
        default=''
    )

    unit = models.CharField(
        max_length=20,
        choices=UNIT_CHOICES,
        default='Pieces'
    )

    transport_type = models.CharField(
        max_length=20,
        choices=TRANSPORT_CHOICES,
        default='Road'
    )

    weight = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )

    shipment_date = models.DateField()

    status = models.CharField(
        max_length=30,
        choices=STATUS_CHOICES,
        default='Booked'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.tracking_id
