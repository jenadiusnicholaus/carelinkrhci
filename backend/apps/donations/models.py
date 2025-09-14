from django.db import models
from django.conf import settings

class Donation(models.Model):
    SOURCE_CHOICES = [
        ('web', 'Web'),
        ('mobile', 'Mobile'),
        ('referral', 'Referral'),
    ]
    PAYMENT_METHOD_CHOICES = [
        ('MobileMoney', 'Mobile Money'),
        ('Card', 'Card'),
    ]
    STATUS_CHOICES = [
        ('Initiated', 'Initiated'),
        ('Succeeded', 'Succeeded'),
        ('Failed', 'Failed'),
        ('Refunded', 'Refunded'),
    ]
    case = models.ForeignKey('beneficiaries.PatientCase', on_delete=models.CASCADE, related_name='donations')
    donor = models.ForeignKey('users.User', on_delete=models.SET_NULL, null=True, blank=True, related_name='donations')
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    currency = models.CharField(max_length=10)
    source = models.CharField(max_length=10, choices=SOURCE_CHOICES)
    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHOD_CHOICES)
    is_anonymous = models.BooleanField(default=False)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Initiated')
    payment_ref = models.CharField(max_length=100, blank=True, null=True)
    invoice = models.ForeignKey('Invoice', on_delete=models.SET_NULL, null=True, blank=True, related_name='donations')
    receipt = models.ForeignKey('Receipt', on_delete=models.SET_NULL, null=True, blank=True, related_name='donations')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Donation {self.id} - {self.amount} {self.currency}"

class Invoice(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Paid', 'Paid'),
        ('Cancelled', 'Cancelled'),
        ('Expired', 'Expired'),
    ]
    invoice_number = models.CharField(max_length=50, unique=True)
    case = models.ForeignKey('beneficiaries.PatientCase', on_delete=models.CASCADE, related_name='invoices')
    donor_contact = models.JSONField(default=dict)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    currency = models.CharField(max_length=10)
    due_at = models.DateTimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    payment_link = models.URLField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Invoice {self.invoice_number}"

class Receipt(models.Model):
    receipt_number = models.CharField(max_length=50, unique=True)
    donation = models.ForeignKey('Donation', on_delete=models.CASCADE, related_name='receipts')
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    currency = models.CharField(max_length=10)
    issued_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Receipt {self.receipt_number}"

class Refund(models.Model):
    STATUS_CHOICES = [
        ('Requested', 'Requested'),
        ('Approved', 'Approved'),
        ('Declined', 'Declined'),
        ('Processed', 'Processed'),
    ]
    donation = models.ForeignKey('Donation', on_delete=models.CASCADE, related_name='refunds')
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    reason_code = models.CharField(max_length=100)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Requested')
    processed_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Refund {self.id} - {self.amount}"
