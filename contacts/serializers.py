from rest_framework import serializers

from .models import Contact


class ContactSerializer(serializers.ModelSerializer):
    phone = serializers.CharField(source='number')
    whatsapp = serializers.CharField(source='number')

    class Meta:
        model = Contact
        fields = ('phone', 'whatsapp', 'telegram','email', 'instagram')
