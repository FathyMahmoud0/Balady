from .models import Event,EventSponsor , Service ,Banner , News ,NewsSponsor
from rest_framework import serializers 

class SponsorImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = EventSponsor
        fields = ['image']


class GetEventsSerializer(serializers.ModelSerializer):
    sponsors_images = SponsorImageSerializer(many=True, read_only=True)
    class Meta:
        model = Event
        fields = ['name' 
                  , 'description' 
                  , 'image' 
                  , 'date' 
                  , 'created_at' 
                  , 'end_date' 
                  , 'location'
                  , 'click_url'
                  ,'sponsors_images']
        
        



class GetServicesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = ['name' , 'description' , 'icon']
        
class BannerSerializer(serializers.ModelSerializer):

    class Meta:
        model = Banner
        fields = ['image', 'click_url', 'date_time']



class SponsorNewsImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = NewsSponsor
        fields = ['image']


class GetNewsSerializer(serializers.ModelSerializer):
    sponsors_images = SponsorImageSerializer(many=True, read_only=True)
    class Meta:
        model = News
        fields = ['name' 
                  , 'description' 
                  , 'image' 
                  , 'date' 
                  , 'created_at' 
                  , 'end_date' 
                  , 'location'
                  , 'click_url'
                  ,'sponsors_images']
        