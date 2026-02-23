from rest_framework import generics
from rest_framework.permissions import AllowAny
from .models import Event ,Service ,Banner ,News
from .serializers import GetEventsSerializer , GetServicesSerializer ,BannerSerializer ,GetNewsSerializer ,SponsorNewsImageSerializer
from .pagination import StandardResultsSetPagination



class GetEvent(generics.ListAPIView):
    
    queryset = Event.objects.all()
    serializer_class = GetEventsSerializer
    pagination_class = StandardResultsSetPagination
    permission_classes = [AllowAny]
    
    
class GetService(generics.ListAPIView):
    
    queryset = Service.objects.all()
    serializer_class = GetServicesSerializer
    pagination_class = StandardResultsSetPagination
    permission_classes = [AllowAny]


class BannerListView(generics.ListAPIView):
    queryset = Banner.objects.all().order_by('-created_at')
    serializer_class = BannerSerializer
    permission_classes = [AllowAny]
    
    
    
class GetNews(generics.ListAPIView):
    
    queryset = News.objects.all()
    serializer_class = GetNewsSerializer
    pagination_class = StandardResultsSetPagination
    permission_classes = [AllowAny]
    