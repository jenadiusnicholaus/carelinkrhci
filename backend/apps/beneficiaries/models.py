from django.db import models
import uuid

class Patient(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    dob = models.DateField(null=True, blank=True)
    gender = models.CharField(max_length=10, null=True, blank=True)
    city = models.CharField(max_length=100, null=True, blank=True)
    region = models.CharField(max_length=100, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class PatientCase(models.Model):
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('published', 'Published'),
        ('completed', 'Completed'),
    ]
    
    CURRENCY_CHOICES = [
        ('USD', 'US Dollar'),
        ('TZS', 'Tanzanian Shilling'),
        ('EUR', 'Euro'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='cases')
    title = models.CharField(max_length=200)
    diagnosis = models.TextField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    target_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)
    currency = models.CharField(max_length=3, choices=CURRENCY_CHOICES, default='USD')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    @property
    def amount_raised(self):
        """Calculate total amount raised from donations"""
        from apps.donations.models import Donation
        return Donation.objects.filter(
            case=self, 
            status='completed'
        ).aggregate(
            total=models.Sum('amount')
        )['total'] or 0.00

    @property
    def funding_percentage(self):
        """Calculate percentage of target amount raised"""
        if self.target_amount > 0:
            return min(100, (float(self.amount_raised) / float(self.target_amount)) * 100)
        return 0

    @property
    def remaining_amount(self):
        """Calculate remaining amount needed"""
        return max(0, self.target_amount - self.amount_raised)

class TreatmentStep(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    case = models.ForeignKey(PatientCase, on_delete=models.CASCADE, related_name='treatment_steps')
    title = models.CharField(max_length=200)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    planned_date = models.DateField(null=True, blank=True)
    actual_date = models.DateField(null=True, blank=True)
    order_index = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class BudgetItem(models.Model):
    CATEGORY_CHOICES = [
        ('hospital_fees', 'Hospital Fees'),
        ('medical_staff', 'Medical Staff'),
        ('medication', 'Medication'),
        ('supplies', 'Supplies'),
        ('transport', 'Transport'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='budget_items')
    case = models.ForeignKey(PatientCase, on_delete=models.CASCADE, related_name='budget_items')
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    cost = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    expected_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.category} - {self.cost}"

class MedicalRecord(models.Model):
    RECORD_TYPE_CHOICES = [
        ('lab_result', 'Lab Result'),
        ('xray', 'X-Ray'),
        ('ct_scan', 'CT Scan'),
        ('mri', 'MRI'),
        ('report', 'Medical Report'),
        ('prescription', 'Prescription'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    case = models.ForeignKey(PatientCase, on_delete=models.CASCADE, related_name='medical_records')
    record_type = models.CharField(max_length=50, choices=RECORD_TYPE_CHOICES)
    file_url = models.URLField(null=True, blank=True)
    notes = models.TextField(null=True, blank=True)
    uploaded_by = models.CharField(max_length=100, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.record_type} - {self.case.title}"