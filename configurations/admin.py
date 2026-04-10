from django.contrib import admin
from .models import Lead, Package, SubPackage, RequirementForm

@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    search_fields = ('lead_name', 'lead_emails', 'lead_company', 'status')
    list_filter = ('status', 'assigned_to')
    list_display = ('lead_name', 'lead_company', 'status', 'assigned_to')

class SubPackageInline(admin.StackedInline):
    model = SubPackage
    extra = 1

@admin.register(Package)
class PackageAdmin(admin.ModelAdmin):
    list_display = ('package_name', 'amount', 'created_at')
    search_fields = ('package_name',)
    inlines = [SubPackageInline]

@admin.register(SubPackage)
class SubPackageAdmin(admin.ModelAdmin):
    list_display = ('sub_package_name', 'package', 'amount', 'is_active')
    list_filter = ('package', 'is_active')
    search_fields = ('sub_package_name', 'package__package_name')

@admin.register(RequirementForm)
class RequirementFormAdmin(admin.ModelAdmin):
    list_display = ('lead', 'package', 'created_at')
    list_filter = ('package', 'created_at')
    search_fields = ('lead__lead_name', 'package__package_name')
