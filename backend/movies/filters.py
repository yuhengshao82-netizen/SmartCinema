# movies/filters.py
from django_filters import rest_framework as filters
from .models import Movie
from django.db.models import Q

class MovieFilter(filters.FilterSet):
    # 1. 对应前端 filterParams.min_rating
    min_rating = filters.NumberFilter(field_name="rating", lookup_expr='gte')
    max_rating = filters.NumberFilter(field_name="rating", lookup_expr='lte')
    
    # 2. 对应前端 filterParams.category_name (跨表查 category 里的 name)
    category_name = filters.CharFilter(field_name="category__name", lookup_expr="icontains")
    
    # 3. 对应之前 get_queryset 里的 tags
    tags = filters.CharFilter(field_name="tags__name", lookup_expr="icontains")

    # 4. 对应前端 filterParams.search (使用自定义方法)
    search = filters.CharFilter(method='custom_search_filter')

    class Meta:
        model = Movie
        # 注意：这里只放模型里存在的字段，自定义的字段（如 min_rating, search）在上面定义了就行
        fields = ['category']

    def custom_search_filter(self, queryset, name, value):
        if not value:
            return queryset
        return queryset.filter(
            Q(title__icontains=value) | 
            Q(summary__icontains=value) |
            Q(director__name__icontains=value)
        ).distinct()