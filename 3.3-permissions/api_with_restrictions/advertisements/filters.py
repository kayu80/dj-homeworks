from django_filters import rest_framework as filters

from advertisements.models import Advertisement


class AdvertisementFilter(filters.FilterSet):

    created_at = filters.DateFromToRangeFilter()
    is_favourite = filters.BooleanFilter(
        method='filter_is_favourite',
        label='В избранном',
    )

    class Meta:
        model = Advertisement
        fields = ('status', 'creator', 'created_at', 'is_favourite')

    def filter_is_favourite(self, queryset, name, value):
        user = self.request.user
        if not user.is_authenticated:
            return queryset.none()
        queryset = queryset.filter(favourites__user=user)
        if not value:
            queryset = queryset.exclude(favourites__user=user)
        return queryset.distinct()
