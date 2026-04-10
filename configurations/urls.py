from django.urls import path
from .views import LeadCSVImportView, LeadCSVExportView,LoginUserListView,ASCFilterListView, AgentCSVUpdateView, PackageListView, RequirementFormView, LeadImportSummaryView

urlpatterns = [
    path("leads/import-csv/", LeadCSVImportView.as_view()),
    path("leads/export-csv/", LeadCSVExportView.as_view()),
    path("leads/import-summary/", LeadImportSummaryView.as_view()),

    path("users/", LoginUserListView.as_view()),
    path("users/<int:pk>/", LoginUserListView.as_view()),
    path("leads/agent-csv-update/", AgentCSVUpdateView.as_view()),

    path("asc-filters/", ASCFilterListView.as_view()),
    path("packages/", PackageListView.as_view()),
    path("requirements/", RequirementFormView.as_view()),
]
