import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'CRMProject.settings')
django.setup()

from requirements.models import Question

# List all file-type questions in Website Development (service 32) and Content Management (37)
file_qs = Question.objects.filter(service_id__in=[32, 37], answer_type='file')
print("All file-type questions:")
for q in file_qs:
    print(f"  ID={q.id}, service={q.service_id}, section='{q.section}', label='{q.label}', order={q.order}")

# Remove duplicates: keep only the FIRST of each label per service
seen = {}
to_delete = []
for q in Question.objects.filter(service_id=32, answer_type='file').order_by('id'):
    key = (q.service_id, q.label)
    if key in seen:
        to_delete.append(q.id)
        print(f"  -> Deleting duplicate ID={q.id} label='{q.label}'")
    else:
        seen[key] = q.id

if to_delete:
    Question.objects.filter(id__in=to_delete).delete()
    print(f"Deleted {len(to_delete)} duplicate(s).")
else:
    print("No duplicates found.")

# Verify remaining
print("\nRemaining file questions for service 32:")
for q in Question.objects.filter(service_id=32, answer_type='file').order_by('id'):
    print(f"  ID={q.id}, section='{q.section}', label='{q.label}'")
