from django.shortcuts import render, redirect, get_object_or_404
from .models import Donation
from apps.beneficiaries.models import PatientCase

def make_donation(request, case_id):
    case = get_object_or_404(PatientCase, id=case_id)
    donation_amounts = [10, 28, 56, 150]
    if request.method == 'POST':
        amount = request.POST.get('amount')
        donor = request.user if request.user.is_authenticated else None
        donation = Donation.objects.create(
            case=case,
            donor=donor,
            amount=amount,
            currency=case.currency,
            source='web',
            payment_method='MobileMoney',  # or get from form
            status='Initiated'
        )
        # Redirect to payment gateway or confirmation
        return redirect('donation_success', donation.id)
    return render(request, 'make_donation.html', {
        'case': case,
        'donation_amounts': donation_amounts,
        # ...other context...
    })
