import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'CRMProject.settings')
django.setup()

from requirements.models import Question, ServiceArea

# Website Development = service id 32
sa = ServiceArea.objects.get(id=32)
section = ' Section 2: Content Requirements'

# Check if already exists
existing = Question.objects.filter(service=sa, label='Upload Images / Videos')
if existing.exists():
    print("Questions already exist:", [q.id for q in existing])
else:
    q1 = Question.objects.create(
        service=sa,
        label='Upload Images / Videos',
        answer_type='file',
        section=section,
        order=99
    )
    q2 = Question.objects.create(
        service=sa,
        label='Upload Additional Files / Documents',
        answer_type='file',
        section=section,
        order=100
    )
    print(f"Created questions: {q1.id}, {q2.id}")
