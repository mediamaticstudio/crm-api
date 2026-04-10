"""
Adds 'Logo Availability' (radio: Yes/No) to the Business Requirements service
in the 'Business Requirements Details' section, right after existing questions.

Run with: python fix_logo_section.py
"""

import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'CRMProject.settings')
django.setup()

from requirements.models import Question, ServiceArea

# Find the Business Requirements service
try:
    svc = ServiceArea.objects.get(name='Business Requirements')
except ServiceArea.DoesNotExist:
    print("ERROR: 'Business Requirements' service not found. Available services:")
    for s in ServiceArea.objects.all():
        print(f"  - {s.name}")
    exit(1)

TARGET_SECTION = 'Business Requirements Details'

# Check if logo availability already exists in this service
existing = Question.objects.filter(
    service=svc,
    label__icontains='logo'
)
if existing.exists():
    print("Logo question already exists in Business Requirements:")
    for q in existing:
        print(f"  ID={q.id} | Section='{q.section}' | Label='{q.label}'")
    print("No changes made.")
else:
    # Get the current max order in that section
    max_order = (
        Question.objects
        .filter(service=svc, section=TARGET_SECTION)
        .order_by('-order')
        .values_list('order', flat=True)
        .first()
    ) or 0

    q = Question.objects.create(
        service=svc,
        section=TARGET_SECTION,
        label='Logo Availability',
        answer_type='radio',
        options=['Yes', 'No'],
        is_required=True,
        order=max_order + 1
    )
    print(f"✓ Created: ID={q.id} | Service='{svc.name}' | Section='{q.section}' | Label='{q.label}' | Order={q.order}")
