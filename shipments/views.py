
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .forms import ShipmentForm
from .models import Shipment


@login_required(login_url='login')
def book_shipment(request):

    if request.method == 'POST':

        form = ShipmentForm(request.POST)

        if form.is_valid():

            shipment = form.save(commit=False)
            shipment.customer = request.user
            shipment.save()

            return render(
                request,
                'booking_success.html',
                {'shipment': shipment}
            )

    else:

        selected_category = request.GET.get('cargo_type', '')
        selected_product = request.GET.get('product_name', '')

        valid_categories = dict(Shipment.CARGO_TYPES)

        initial_data = {}

        if selected_category in valid_categories:
            initial_data['cargo_type'] = selected_category

        if selected_product:
            initial_data['product_name'] = selected_product

        form = ShipmentForm(initial=initial_data)

    return render(
        request,
        'booking.html',
        {'form': form}
    )
