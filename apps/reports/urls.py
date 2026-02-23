from django.urls import path
from .views import ReportTypeListView , UserReportsListView
from . import views
urlpatterns = [
    path('types/', ReportTypeListView.as_view(), name='report-types'),
    path('create/', views.create_report, name='create-report'),
    path('my-reports/', UserReportsListView.as_view(), name='my-reports'),
]