from django.urls import path
from . import views

urlpatterns = [
    path('get_events/',views.GetEvent.as_view(), name='events-list'),
    path('get_services/',views.GetService.as_view(), name='services-list'),
    path('banners/', views.BannerListView.as_view(), name='banners-list'),
    path('get_news/',views.GetNews.as_view(), name='news-list'),

]