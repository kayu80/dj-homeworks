from rest_framework.permissions import BasePermission


class IsOwnerOrAdmin(BasePermission):
    
    def has_object_permission(self, request, view, obj):
        if not request.user.is_authenticated:
            return False
        return request.user.is_staff or obj.creator == request.user


class NotCreator(BasePermission):

    def has_object_permission(self, request, view, obj):
        return obj.creator != request.user
