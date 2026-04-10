from rest_framework import serializers
from .models import Lead, Package, SubPackage, RequirementForm

class LeadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lead
        fields = "__all__"

class SubPackageSerializer(serializers.ModelSerializer):
    class Meta:
        model = SubPackage
        fields = "__all__"

class PackageSerializer(serializers.ModelSerializer):
    sub_packages = SubPackageSerializer(many=True, read_only=True)
    class Meta:
        model = Package
        fields = "__all__"

class RequirementFormSerializer(serializers.ModelSerializer):
    class Meta:
        model = RequirementForm
        fields = "__all__"
