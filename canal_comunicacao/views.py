from rest_framework import viewsets, permissions
from .models import CanalComunicacao
from .serializers import CanalComunicacaoSerializer


class IsAdminOrReadOnly(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True

        if not request.user or not request.user.is_authenticated:
            return False

        if request.user.is_staff or request.user.is_superuser:
            return True

        perfil = getattr(request.user, 'perfil', None)
        return bool(perfil and perfil.role == 'ADMIN')


class CanalComunicacaoViewSet(viewsets.ModelViewSet):
    queryset = CanalComunicacao.objects.all().order_by('-date', '-time')
    serializer_class = CanalComunicacaoSerializer
    permission_classes = [IsAdminOrReadOnly]

    def perform_create(self, serializer):
        user = self.request.user
        nome_autor = user.get_full_name().strip() or user.username
        serializer.save(author=nome_autor)