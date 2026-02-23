from django.db import models

class Event(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    image = models.ImageField(upload_to='apps/home/main-images/')
    
    created_at = models.DateTimeField(auto_now_add=True)
    date = models.DateTimeField()
    end_date = models.DateTimeField()
    
    click_url = models.URLField(blank=True, null=True)
    location = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Event"
        verbose_name_plural = "Events"

class EventSponsor(models.Model):
    event = models.ForeignKey(Event, related_name='sponsors', on_delete=models.CASCADE)
    image = models.ImageField(upload_to='apps/home/sponsor-images/')

    def __str__(self):
        return f"Sponsor for {self.event.name}"
    
    
    
    
class Service(models.Model):
    
    name = models.CharField(max_length=20)
    
    description = models.TextField(max_length=200)
    
    icon = models.ImageField(upload_to='apps/home/icons')


    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Service"
        verbose_name_plural = "Services"
    
    
class Banner(models.Model):
    image = models.ImageField(upload_to='apps/home/banners')
    click_url = models.URLField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Banner {self.id}"

    class Meta:
        ordering = ['-created_at'] 
        verbose_name = "Banner"
        verbose_name_plural = "Banners"
        
        
        

class News(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    image = models.ImageField(upload_to='apps/home/news-images/')
    
    created_at = models.DateTimeField(auto_now_add=True)
    date = models.DateTimeField()
    end_date = models.DateTimeField()
    
    click_url = models.URLField(blank=True, null=True)
    location = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Event"
        verbose_name_plural = "Events"

class NewsSponsor(models.Model):
    event = models.ForeignKey(News, related_name='sponsors', on_delete=models.CASCADE)
    image = models.ImageField(upload_to='apps/home/sponsor-news-images/')

    def __str__(self):
        return f"Sponsor for {self.new.name}"
    