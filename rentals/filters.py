from django_filters import rest_framework as filters
from .models import Property

class PropertyFilter(filters.FilterSet):
    # 'icontains' makes the search case-insensitive and checks if text exists inside the string
    location = filters.CharFilter(field_name="location", lookup_expr="icontains")
    
    # Price constraints using less-than-or-equal and greater-than-or-equal
    min_price = filters.NumberFilter(field_name="price_per_night", lookup_expr="gte")
    max_price = filters.NumberFilter(field_name="price_per_night", lookup_expr="lte")

    class Meta:
        model = Property
        fields = ['location', 'min_price', 'max_price']