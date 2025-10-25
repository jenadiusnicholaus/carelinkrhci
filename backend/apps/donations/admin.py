from django.contrib import admin
from .models import Donation, Invoice, Receipt, Refund

@admin.register(Donation)
class DonationAdmin(admin.ModelAdmin):
    list_display = ('id', 'case', 'donor', 'amount', 'currency', 'status', 'created_at')
    list_filter = ('status', 'currency', 'payment_method', 'source')
    search_fields = ('id', 'payment_ref', 'donor__email')

@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = ('invoice_number', 'case', 'amount', 'currency', 'status', 'due_at', 'created_at')
    list_filter = ('status', 'currency')
    search_fields = ('invoice_number',)

@admin.register(Receipt)
class ReceiptAdmin(admin.ModelAdmin):
    list_display = ('receipt_number', 'donation', 'amount', 'currency', 'issued_at')
    search_fields = ('receipt_number',)

@admin.register(Refund)
class RefundAdmin(admin.ModelAdmin):
    list_display = ('id', 'donation', 'amount', 'status', 'processed_by', 'created_at')
    list_filter = ('status',)
    search_fields = ('id', 'donation__id')
