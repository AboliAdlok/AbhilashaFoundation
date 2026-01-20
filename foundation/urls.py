from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('events/', views.events, name='events'),
    path('events/<int:event_id>/', views.event_detail, name='event_detail'),
    path('volunteers/', views.volunteers, name='volunteers'),
    path('volunteers/<int:volunteer_id>/', views.volunteer_detail, name='volunteer_detail'),
    path('about/', views.about, name='about'),
    path('api/donate/', views.submit_donation, name='submit_donation'),
    path('api/volunteer/', views.submit_volunteer, name='submit_volunteer'),
]
