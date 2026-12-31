from django.db.models import Q
from rest_framework import status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet

from advertisements.filters import AdvertisementFilter
from advertisements.models import Advertisement, AdvertisementStatusChoices, Favorite
from advertisements.permissions import IsOwnerOrAdmin, NotCreator
from advertisements.serializers import AdvertisementSerializer


class AdvertisementViewSet(ModelViewSet):

    queryset = Advertisement.objects.all()
    serializer_class = AdvertisementSerializer
    filterset_class = AdvertisementFilter

    def get_queryset(self):
        
        qs = Advertisement.objects.all()
        user = self.request.user
        if user.is_authenticated and user.is_staff:
            return qs
        if user.is_authenticated:
            return qs.exclude(
                Q(status=AdvertisementStatusChoices.DRAFT)
                & ~Q(creator=user)
            )
        return qs.exclude(status=AdvertisementStatusChoices.DRAFT)

    def get_permissions(self):
        
        if self.action in ('create', 'update', 'partial_update', 'destroy'):
            return [IsAuthenticated(), IsOwnerOrAdmin()]
        return []

    @action(
        methods=('post',),
        detail=True,
        permission_classes=(IsAuthenticated, NotCreator),
    )
    def favourite(self, request, pk=None):
        
        advertisement = self.get_object()
        Favorite.objects.get_or_create(
            user=request.user,
            advertisement=advertisement,
        )
        return Response(
            {'detail': 'Добавлено в избранное'},
            status=status.HTTP_201_CREATED,
        )
