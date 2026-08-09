from rest_framework import viewsets, status
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from django.contrib.auth.models import User
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.generics import CreateAPIView

from events.models import Event, Registration
from .permissions import IsAdminOrReadOnly
from events.serializers import EventSerializer, RegistrationSerializer, UserSerializer

# Create your views here.

class UserRegisterView(CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [AllowAny]

class EventViewSet(viewsets.ModelViewSet):
    queryset = Event.objects.all()
    serializer_class = EventSerializer
    permission_classes = [IsAdminOrReadOnly]

class RegistrationViewSet(viewsets.ModelViewSet):
    serializer_class = RegistrationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        return Registration.objects.filter(
            user = self.request.user,
        )

    def create(self, request, *args, **kwargs):

        event_id = request.data.get('event')

        event = get_object_or_404(
            Event,
            id=event_id
        )

        # Check duplicate registration
        already_registered = Registration.objects.filter(
            user=request.user,
            event=event
        ).exists()

        if already_registered:
            return Response(
                {
                    "error": "You are already registered for this event."
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        # Check event capacity
        registration_count = Registration.objects.filter(
            event=event
        ).count()

        if registration_count >= event.capacity:
            return Response(
                {
                    "error": "This event is full."
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        # Create registration
        serializer = self.get_serializer(
            data=request.data
        )

        serializer.is_valid(raise_exception=True)

        serializer.save(
            user=request.user
        )

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )
