from rest_framework import viewsets
from .models import ServiceArea, ClientResponse
from .serializers import ServiceAreaSerializer, ClientResponseSerializer

from rest_framework.response import Response
from rest_framework import status

class ServiceAreaViewSet(viewsets.ModelViewSet):
    queryset = ServiceArea.objects.all()
    serializer_class = ServiceAreaSerializer
    
    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        return Response({
            "status": "success",
            "data": serializer.data
        })

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)
        return Response({
            "status": "success",
            "data": serializer.data
        })

class ClientResponseViewSet(viewsets.ModelViewSet):
    queryset = ClientResponse.objects.all()
    serializer_class = ClientResponseSerializer

    def get_queryset(self):
        queryset = ClientResponse.objects.all()
        user = self.request.user
        
        # Admin-level data isolation
        if user and user.role and user.role.name in ["ADMIN", "SUPERVISOR"]:
            from django.db.models import Q
            queryset = queryset.filter(
                Q(lead__assigned_to__asc_code=user.asc_code) |
                Q(lead__asc_code=user.asc_code)
            )

        lead_id = self.request.query_params.get('lead')
        service_id = self.request.query_params.get('service')
        if lead_id:
            queryset = queryset.filter(lead_id=lead_id)
        if service_id:
            queryset = queryset.filter(service_id=service_id)
        return queryset

    def _process_response_data(self, request):
        import json
        data = request.data.copy() if hasattr(request.data, 'copy') else request.data
        answers_data = None
        
        # If it's multipart handling
        if 'answers_data' in request.data:
            answers_data = json.loads(request.data.get('answers_data'))
            for answer in answers_data:
                # Support single file upload for field file_{question_id}
                file_obj = request.FILES.get(f"file_{answer['question']}")
                if file_obj:
                    answer['file_upload'] = file_obj
                    
                # Support multi-file upload (file_{question_id}_{idx})
                # We need to collect all for a question if there are many
                # But currently Answer model has only one file_upload field.
                # If there are multiple, we'd need multiple Answer records.
                # The frontend sends file_{questionId}_{idx}.
                # The frontend also calculates answer_text as comma separated names.
            
            data = {
                'lead': request.data.get('lead'),
                'service': request.data.get('service'),
            }
        return data, answers_data

    def create(self, request, *args, **kwargs):
        data, answers_data = self._process_response_data(request)
        serializer = self.get_serializer(data=data)
        if answers_data:
            serializer.initial_data['answers'] = answers_data
        
        if serializer.is_valid():
            serializer.save()
            return Response({
                "status": "success",
                "message": "Response saved successfully",
                "data": serializer.data
            }, status=status.HTTP_201_CREATED)
        return Response({
            "status": "error",
            "message": serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)

    def update(self, request, *args, **kwargs):
        instance = self.get_object()
        data, answers_data = self._process_response_data(request)
        serializer = self.get_serializer(instance, data=data, partial=True)
        if answers_data:
            serializer.initial_data['answers'] = answers_data
        
        if serializer.is_valid():
            serializer.save()
            return Response({
                "status": "success",
                "message": "Response updated successfully",
                "data": serializer.data
            })
        return Response({
            "status": "error",
            "message": serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)
