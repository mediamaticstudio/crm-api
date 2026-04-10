from django.db import models
from configurations.models import Lead

class ServiceArea(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name

class Question(models.Model):
    ANSWER_TYPES = [
        ('text', 'Short Answer'),
        ('textarea', 'Paragraph'),
        ('radio', 'Multiple Choice'),
        ('checkbox', 'Checkbox'),
        ('dropdown', 'Dropdown'),
        ('file', 'File Upload'),
    ]
    service = models.ForeignKey(ServiceArea, on_delete=models.CASCADE, related_name='questions')
    section = models.CharField(max_length=100, blank=True, null=True)
    label = models.CharField(max_length=255)
    answer_type = models.CharField(max_length=20, choices=ANSWER_TYPES)
    options = models.JSONField(blank=True, null=True, help_text="JSON array of strings for radio/checkbox/dropdown")
    is_required = models.BooleanField(default=False)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.service.name} - {self.label}"

class ClientResponse(models.Model):
    lead = models.ForeignKey(Lead, on_delete=models.CASCADE, related_name='requirement_responses')
    service = models.ForeignKey(ServiceArea, on_delete=models.CASCADE)
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Response from {self.lead.lead_name} for {self.service.name}"

class Answer(models.Model):
    response = models.ForeignKey(ClientResponse, on_delete=models.CASCADE, related_name='answers')
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    answer_text = models.TextField(blank=True, null=True)
    file_upload = models.FileField(upload_to='requirements_files/', null=True, blank=True)
    
    def __str__(self):
        return f"Ans for {self.question.label}"
