
from django import forms
from .models import Shipment


class ShipmentForm(forms.ModelForm):

    class Meta:
        model = Shipment

        fields = [
            'sender_name',
            'sender_phone',
            'sender_address',
            'receiver_name',
            'receiver_phone',
            'receiver_address',
            'cargo_type',
            'product_name',
            'unit',
            'transport_type',
            'weight',
            'shipment_date',
        ]

        widgets = {
            'sender_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter sender name'
            }),

            'sender_phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter sender phone number'
            }),

            'sender_address': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 2,
                'placeholder': 'Enter pickup address'
            }),

            'receiver_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter receiver name'
            }),

            'receiver_phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter receiver phone number'
            }),

            'receiver_address': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 2,
                'placeholder': 'Enter delivery address'
            }),

            'cargo_type': forms.Select(attrs={
                'class': 'form-select'
            }),

            'product_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter product name'
            }),

            'unit': forms.Select(attrs={
                'class': 'form-select'
            }),

            'transport_type': forms.Select(attrs={
                'class': 'form-select'
            }),

            'weight': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter weight in KG',
                'min': '0.01',
                'step': '0.01'
            }),

            'shipment_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
        }
