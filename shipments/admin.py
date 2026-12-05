
from django.contrib import admin
from .models import Shipment


@admin.register(Shipment)
class ShipmentAdmin(admin.ModelAdmin):

    list_display = (
        'tracking_id',
        'sender_name',
        'receiver_name',
        'cargo_type',
        'weight',
        'status',
        'shipment_date',
    )

    list_filter = ('status', 'cargo_type', 'shipment_date')

    search_fields = (
        'tracking_id',
        'sender_name',
        'receiver_name',
    )

    list_editable = ('status',)

    readonly_fields = ('tracking_id', 'created_at')
