from rest_framework import serializers
from .models import ReportType, Report, ReportImage

class ReportTypeSerializer(serializers.ModelSerializer):

    class Meta:
        model = ReportType
        fields = [ 'icon', 'name', 'description']

class CreateReportSerializer(serializers.ModelSerializer):
    deion = serializers.CharField(source='description')
    report_type_id = serializers.PrimaryKeyRelatedField(
        queryset=ReportType.objects.all(), source='report_type'
    )
    images_or_files = serializers.ListField(
        child=serializers.FileField(), required=False, write_only=True
    )

    class Meta:
        model = Report
        fields = ['report_type_id', 'images_or_files', 'location', 'lat', 'long', 'address', 'deion']

    def create(self, validated_data):
        images_data = validated_data.pop('images_or_files', [])
        report = Report.objects.create(**validated_data)
        for image in images_data:
            ReportImage.objects.create(report=report, image=image)
        return report

class ReportImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReportImage
        fields = ['image']

class UserReportSerializer(serializers.ModelSerializer):
    deion = serializers.CharField(source='description')
    report_type = serializers.CharField(source='report_type.name', read_only=True)
    images = ReportImageSerializer(many=True, read_only=True)

    class Meta:
        model = Report
        fields = ['id', 'report_type', 'deion', 'images', 'location', 'created_at', 'status']
        
class ReportImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReportImage
        fields = ['image']

class UserReportSerializer(serializers.ModelSerializer):
    deion = serializers.CharField(source='description')
    report_type = serializers.CharField(source='report_type.name', read_only=True)
    images = ReportImageSerializer(many=True, read_only=True)

    class Meta:
        model = Report
        fields = ['report_type', 'deion', 'images', 'location', 'created_at', 'status']