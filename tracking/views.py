
from django.shortcuts import render
from shipments.models import Shipment


def track_shipment(request):

    tracking_id = request.GET.get('tracking_id', '').strip()

    shipment = None
    error = None
    status_steps = []

    if tracking_id:
        try:
            shipment = Shipment.objects.get(
                tracking_id__iexact=tracking_id
            )

            steps = [
                choice[0]
                for choice in Shipment.STATUS_CHOICES
            ]

            current_index = steps.index(shipment.status)

            for index, step in enumerate(steps):
                status_steps.append({
                    'name': step,
                    'completed': index <= current_index
                })

        except Shipment.DoesNotExist:
            error = 'Invalid Tracking ID. Please check and try again.'

    return render(request, 'tracking.html', {
        'shipment': shipment,
        'error': error,
        'tracking_id': tracking_id,
        'status_steps': status_steps
    })
