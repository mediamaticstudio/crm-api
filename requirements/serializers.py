from rest_framework import serializers
from .models import ServiceArea, Question, ClientResponse, Answer

class QuestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Question
        fields = ['id', 'section', 'label', 'answer_type', 'options', 'is_required', 'order']

class ServiceAreaSerializer(serializers.ModelSerializer):
    questions = QuestionSerializer(many=True)
    
    class Meta:
        model = ServiceArea
        fields = ['id', 'name', 'description', 'questions']

class AnswerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Answer
        fields = ['question', 'answer_text', 'file_upload']

class ClientResponseSerializer(serializers.ModelSerializer):
    answers = AnswerSerializer(many=True)
    
    class Meta:
        model = ClientResponse
        fields = ['id', 'lead', 'service', 'submitted_at', 'answers']
    
    def create(self, validated_data):
        answers_data = validated_data.pop('answers')
        response = ClientResponse.objects.create(**validated_data)
        for answer_data in answers_data:
            Answer.objects.create(response=response, **answer_data)
        return response

    def update(self, instance, validated_data):
        answers_data = validated_data.pop('answers', [])
        
        # Update instance fields
        instance.lead = validated_data.get('lead', instance.lead)
        instance.service = validated_data.get('service', instance.service)
        instance.save()

        # Update answers: easiest is to delete old ones and recreate
        # Alternatively, find and update, but for forms often full-replace is safer/simpler
        if answers_data:
            instance.answers.all().delete()
            for answer_data in answers_data:
                Answer.objects.create(response=instance, **answer_data)
        
        return instance
