from rest_framework import generics
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter
from .models import Property
from .serializers import PropertySerializer
from .filters import PropertyFilter

class PropertyListCreateAPIView(generics.ListCreateAPIView):
    queryset = Property.objects.all()
    serializer_class = PropertySerializer

    # Assign the filter backends to DRF
    filter_backends = [DjangoFilterBackend, SearchFilter]
    
    # Tie our specific filter layout to this endpoint
    filterset_class = PropertyFilter
    
    # Text search configuration (e.g., checks title or description fields)
    search_fields = ['title', 'description']