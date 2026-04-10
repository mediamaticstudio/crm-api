import os
import django

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'CRMProject.settings')
django.setup()

from configurations.models import Lead

def update_domestic_lead_locations():
    try:
        # Update leads in the 'domestic' database
        updated_count = Lead.objects.using('domestic').all().update(asc_location='Hopes')
        print(f"Successfully updated {updated_count} leads to 'Hopes' in the DOMESTIC database.")
    except Exception as e:
        print(f"Error updating leads: {e}")

if __name__ == "__main__":
    update_domestic_lead_locations()
