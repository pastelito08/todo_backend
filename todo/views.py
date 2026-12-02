from rest_framework import viewsets
from .models import Todo
from .serializers import TodoSerializer
from rest_framework import permissions,filters
from .permissions import IsOwnerOrReadOnly
from .pagination import TodoPagination
from django_filters.rest_framework import DjangoFilterBackend
from .filters import TodoFilter
from rest_framework.decorators import action
from drf_spectacular.utils import extend_schema

class TodoViewSet(viewsets.ModelViewSet):
    pagination_class = TodoPagination
    serializer_class = TodoSerializer
    permission_classes = [permissions.IsAuthenticated,IsOwnerOrReadOnly]
    queryset = Todo.objects.select_related('owner').all()
    
    #def get_queryset(self):
    #    return Todo.objects.filter(owner=self.request.user) (this filters the todos to only show the owner's todos)
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = TodoFilter
    search_fields = ['title', 'description']
    ordering_fields = ['created_at', 'updated_at', 'title', 'completed']
    ordering = ['-created_at']
    
    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
    
    @extend_schema(
        summary="List my todos",
        responses=TodoSerializer(many=True),
    )
    @action(detail=False, methods=['get'])
    def mine(self, request):
        queryset = self.filter_queryset(self.get_queryset()).filter(owner=request.user)
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)

    @extend_schema(
        summary="Mark a todo as completed",
        request=None,
        responses=TodoSerializer,
    )
    @action(detail=True, methods=['post'])
    def complete(self, request, pk=None):
        todo = self.get_object()
        todo.completed = True
        todo.save()
        return Response(self.get_serializer(todo).data)