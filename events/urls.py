from django.urls import path
from rest_framework import routers
from events.views import EventViewSet, RegistrationViewSet, UserRegisterView


routers = routers.DefaultRouter()
routers.register('events',EventViewSet, basename='events')
routers.register('registrations',RegistrationViewSet, basename='registrations')

urlpatterns = routers.urls + [
    path(
        'register/',
        UserRegisterView.as_view(),
        name='register'
    )
]