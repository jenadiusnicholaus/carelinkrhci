from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView, CreateView
from django.urls import reverse_lazy
from .models import MedicalRecord, PatientCase, Patient
from collections import defaultdict

class MedicalRecordListView(ListView):
    model = MedicalRecord
    template_name = 'beneficiaries/medicalrecord_list.html'
    context_object_name = 'records'

class MedicalRecordCreateView(CreateView):
    model = MedicalRecord
    fields = ['case', 'record_type', 'file_url', 'notes']
    template_name = 'beneficiaries/medicalrecord_form.html'
    success_url = reverse_lazy('medicalrecord-list')

def home(request):
    cases = PatientCase.objects.filter(status='published')
    print("DEBUG: Published cases count:", cases.count())
    return render(request, 'home.html', {'cases': cases})

def patient_detail(request, patient_id):
    patient = get_object_or_404(Patient, id=patient_id)
    cases = PatientCase.objects.filter(patient=patient, status='published')
    case = cases.first()  # assuming you want the first case for the patient

    # Get distinct categories and sum per category
    category_sums = {}
    distinct_categories = []
    if case:
        items = case.budget_items.all()
        for item in items:
            if item.category not in category_sums:
                distinct_categories.append(item.category)
                category_sums[item.category] = 0
            category_sums[item.category] += item.cost or 0

    category_display = {
        'hospital_fees': 'Hospital Fees',
        'medical_staff': 'Medical Staff',
        'medication': 'Medication',
        'supplies': 'Supplies',
        'transport': 'Transport',
    }
    category_icons = {
        'hospital_fees': 'fas fa-hospital',
        'medical_staff': 'fas fa-user-md',
        'medication': 'fas fa-pills',
        'supplies': 'fas fa-box',
        'transport': 'fas fa-bus',
    }

    return render(request, 'patient_detail.html', {
        'patient': patient,
        'cases': [case] if case else [],
        'donation_amounts': [10, 28, 56, 150],
        'distinct_categories': distinct_categories,
        'category_sums': category_sums,
        'category_display': category_display,
        'category_icons': category_icons,
    })
