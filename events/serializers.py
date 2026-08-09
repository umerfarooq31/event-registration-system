from django.utils import timezone

from rest_framework import serializers
from django.contrib.auth.models import User

from events.models import Event,Registration

class EventSerializer(serializers.ModelSerializer):
    class Meta:
        model = Event
        fields = '__all__'

    def validate_capacity(self,value):
        if value<=0:
            raise serializers.ValidationError('Capacity must be greater than 0')
        return value

    def validate(self, data):
        start_date = data.get(
            'start_date',
            self.instance.start_date if self.instance else None
        )

        end_date = data.get(
            'end_date',
            self.instance.end_date if self.instance else None
        )

        if start_date and end_date:
            if end_date <= start_date:
                raise serializers.ValidationError(
                    'End date must be greater than start date'
                )

        return data

class RegistrationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Registration
        fields = '__all__'
        read_only_fields = ('user','registered_at')

    def validate_event(self,value):
        if value.start_date < timezone.localdate():
            raise serializers.ValidationError('You cannot register for a past event')
        return value

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            'username',
            'email',
            'password',
        ]
        extra_kwargs = {
            'password': {
                'write_only': True,
            }
        }

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email'),
            password=validated_data['password']
        )

        return user