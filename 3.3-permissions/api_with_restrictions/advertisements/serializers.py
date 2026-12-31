from django.contrib.auth.models import User
from rest_framework import serializers

from advertisements.models import (
    Advertisement,
    AdvertisementStatusChoices,
    Favorite,
)


class UserSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = ('id', 'username', 'first_name', 'last_name')


class AdvertisementSerializer(serializers.ModelSerializer):

    creator = UserSerializer(read_only=True)
    is_favourite = serializers.SerializerMethodField()

    class Meta:
        model = Advertisement
        fields = (
            'id', 'title', 'description', 'creator',
            'status', 'created_at', 'is_favourite',
        )

    def get_is_favourite(self, obj):
        user = self.context['request'].user
        if not user.is_authenticated:
            return False
        return Favorite.objects.filter(user=user, advertisement=obj).exists()

    def create(self, validated_data):
        validated_data["creator"] = self.context["request"].user
        return super().create(validated_data)

    def validate(self, data):
        
        status = data.get(
            'status',
            getattr(self.instance, 'status', None),
        )
        if status != AdvertisementStatusChoices.OPEN:
            return data
        user = self.context['request'].user
        qs = Advertisement.objects.filter(
            creator=user,
            status=AdvertisementStatusChoices.OPEN,
        )
        if self.instance is not None:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.count() >= 10:
            raise serializers.ValidationError(
                'У пользователя не может быть больше 10 открытых объявлений.'
            )
        return data

