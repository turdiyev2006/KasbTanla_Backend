from rest_framework import viewsets, permissions
from .models import Career
from .serializers import CareerSerializer

class IsAdminOrReadOnly(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user and request.user.is_staff

class CareerViewSet(viewsets.ModelViewSet):
    queryset = Career.objects.all().order_by("name")
    serializer_class = CareerSerializer
    permission_classes = [IsAdminOrReadOnly]
