
from rest_framework.response import Response
from rest_framework.views import APIView

from contacts.models import Contact
from contacts.serializers import ContactSerializer


# Create your views here.
class ContactView(APIView):

    def get(self,request):
        context = Contact.objects.first()
        serializer = ContactSerializer(
            context
        )
        return Response(serializer.data)