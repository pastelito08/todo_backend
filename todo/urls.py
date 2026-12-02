from rest_framework.routers import DefaultRouter
from .views import TodoViewSet
from django.urls import path

router = DefaultRouter()
router.register('todo', TodoViewSet, basename='todo')

todo_mine = TodoViewSet.as_view({'get': 'mine'})
todo_complete = TodoViewSet.as_view({'post': 'complete'})

urlpatterns = [
    path('todo/mine/', todo_mine, name='todo-mine'),
    path('todo/<int:pk>/complete/', todo_complete, name='todo-complete'),
]
urlpatterns += router.urls