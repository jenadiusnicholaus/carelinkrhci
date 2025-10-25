from django.core.management.base import BaseCommand
from apps.beneficiaries.models import Patient, PatientCase, BudgetItem, TreatmentStep
from apps.users.models import User
from datetime import date, datetime
from decimal import Decimal

class Command(BaseCommand):
    help = 'Create sample data for the RHCI platform'

    def handle(self, *args, **options):
        self.stdout.write('Creating sample data...')

        # Create sample patients
        patient1 = Patient.objects.create(
            first_name="Maria",
            last_name="Mwalimu", 
            dob=date(2010, 5, 15),
            gender="F",
            city="Mwanza",
            region="Mwanza"
        )

        patient2 = Patient.objects.create(
            first_name="John",
            last_name="Msomi",
            dob=date(2008, 8, 20),
            gender="M", 
            city="Arusha",
            region="Arusha"
        )

        patient3 = Patient.objects.create(
            first_name="Grace",
            last_name="Kimaro",
            dob=date(2012, 3, 10),
            gender="F",
            city="Dodoma", 
            region="Dodoma"
        )

        # Create sample cases
        case1 = PatientCase.objects.create(
            patient=patient1,
            title="Heart Surgery for Maria - Congenital Heart Defect Repair",
            diagnosis="Congenital heart defect requiring surgical intervention",
            status='published'
        )

        case2 = PatientCase.objects.create(
            patient=patient2, 
            title="Orthopedic Surgery for John - Leg Fracture Treatment",
            diagnosis="Complex leg fracture requiring orthopedic surgery",
            status='published'
        )

        case3 = PatientCase.objects.create(
            patient=patient3,
            title="Cleft Lip Repair Surgery for Grace",
            diagnosis="Cleft lip requiring reconstructive surgery",
            status='published'
        )

        # Create sample budget items
        budget_items = [
            # Case 1 - Heart Surgery
            BudgetItem.objects.create(
                patient=patient1, case=case1, category='hospital_fees', 
                cost=Decimal('2500.00'), expected_date=date(2025, 11, 15)
            ),
            BudgetItem.objects.create(
                patient=patient1, case=case1, category='medical_staff',
                cost=Decimal('1800.00'), expected_date=date(2025, 11, 15)
            ),
            BudgetItem.objects.create(
                patient=patient1, case=case1, category='medication',
                cost=Decimal('650.00'), expected_date=date(2025, 11, 20)
            ),
            
            # Case 2 - Orthopedic Surgery  
            BudgetItem.objects.create(
                patient=patient2, case=case2, category='hospital_fees',
                cost=Decimal('1200.00'), expected_date=date(2025, 12, 1)
            ),
            BudgetItem.objects.create(
                patient=patient2, case=case2, category='medical_staff',
                cost=Decimal('800.00'), expected_date=date(2025, 12, 1)
            ),
            BudgetItem.objects.create(
                patient=patient2, case=case2, category='supplies',
                cost=Decimal('450.00'), expected_date=date(2025, 12, 5)
            ),
            
            # Case 3 - Cleft Lip Surgery
            BudgetItem.objects.create(
                patient=patient3, case=case3, category='hospital_fees', 
                cost=Decimal('900.00'), expected_date=date(2025, 11, 25)
            ),
            BudgetItem.objects.create(
                patient=patient3, case=case3, category='medical_staff',
                cost=Decimal('700.00'), expected_date=date(2025, 11, 25)
            ),
        ]

        # Create sample treatment steps
        treatment_steps = [
            # Case 1 steps
            TreatmentStep.objects.create(
                case=case1, title="Pre-operative assessment", 
                status='completed', order_index=1,
                planned_date=date(2025, 10, 20), actual_date=date(2025, 10, 20)
            ),
            TreatmentStep.objects.create(
                case=case1, title="Heart surgery procedure",
                status='pending', order_index=2,
                planned_date=date(2025, 11, 15)
            ),
            TreatmentStep.objects.create(
                case=case1, title="Post-operative care",
                status='pending', order_index=3,
                planned_date=date(2025, 11, 20)
            ),
            
            # Case 2 steps  
            TreatmentStep.objects.create(
                case=case2, title="X-ray and diagnosis",
                status='completed', order_index=1,
                planned_date=date(2025, 10, 15), actual_date=date(2025, 10, 15)
            ),
            TreatmentStep.objects.create(
                case=case2, title="Orthopedic surgery",
                status='pending', order_index=2,
                planned_date=date(2025, 12, 1)
            ),
            
            # Case 3 steps
            TreatmentStep.objects.create(
                case=case3, title="Surgical consultation",
                status='completed', order_index=1, 
                planned_date=date(2025, 10, 10), actual_date=date(2025, 10, 10)
            ),
            TreatmentStep.objects.create(
                case=case3, title="Cleft lip repair surgery",
                status='pending', order_index=2,
                planned_date=date(2025, 11, 25)
            ),
        ]

        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully created sample data:\n'
                f'- {Patient.objects.count()} patients\n' 
                f'- {PatientCase.objects.count()} cases\n'
                f'- {BudgetItem.objects.count()} budget items\n'
                f'- {TreatmentStep.objects.count()} treatment steps'
            )
        )