from urllib import request
from rest_framework import generics
from rest_framework.permissions import AllowAny
from .models import ReportType , Report
from .pagination import StandardResultsSetPagination
from .serializers import ReportTypeSerializer , CreateReportSerializer , UserReportSerializer
from rest_framework.decorators import api_view , permission_classes ,parser_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework import status

class ReportTypeListView(generics.ListAPIView):
    
    queryset = ReportType.objects.all()
    serializer_class = ReportTypeSerializer
    pagination_class = StandardResultsSetPagination
    permission_classes = [AllowAny]
    
    
    
@api_view(['POST'])
@permission_classes([IsAuthenticated])
@parser_classes([MultiPartParser, FormParser]) 
def create_report(request):
    
    serializer = CreateReportSerializer(data = request.data)
    
    if serializer.is_valid():
        serializer.save(user = request.user)
        
        return Response({
                "message": "تم تقديم البلاغ بنجاح"
            }, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
    


class UserReportsListView(generics.ListAPIView):
    
    serializer_class = UserReportSerializer
    pagination_class = StandardResultsSetPagination
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return Report.objects.filter(user=self.request.user)

    def list(self, request, *args, **kwargs):
        response = super().list(request, *args, **kwargs)
        
        if 'results' in response.data:
            response.data['results'] = [
                {"report_information": item} for item in response.data['results']
            ]
        else:
            response.data = [
                {"report_information": item} for item in response.data
            ]
            
        return response