from django.urls import path

from . import views

urlpatterns = [
    path('sensors/', views.SensorListView.as_view()),
    path('sensors/<int:pk>/', views.SensorDetailView.as_view()),
    path('measurements/', views.MeasurementCreateView.as_view()),
]
