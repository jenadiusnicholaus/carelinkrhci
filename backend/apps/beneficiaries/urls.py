from django.urls import path
from .views import MedicalRecordListView, MedicalRecordCreateView

urlpatterns = [
    path('medical-records/', MedicalRecordListView.as_view(), name='medicalrecord-list'),
    path('medical-records/add/', MedicalRecordCreateView.as_view(), name='medicalrecord-add'),
]