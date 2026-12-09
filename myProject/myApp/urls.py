
from django.urls import path
from .views import (
    index_view,
    addPost_view,
    viewPost_view,
    updatePost_view,
    deletePost_view,
    addComment_view,
)

urlpatterns = [
    # Public homepage
    path('', index_view.as_view(), name='index'),

    # Admin announcement management
    path('add_post/', addPost_view.as_view(), name='add_post'),
    path('view/<int:pk>/', viewPost_view.as_view(), name='view_post'),
    path('view/edit/<int:pk>/', updatePost_view.as_view(), name='update_post'),
    path('view/<int:pk>/delete/', deletePost_view.as_view(), name='delete_post'),

    # Public comment submission
    path('view/<int:pk>/comment/', addComment_view.as_view(), name='add_comment'),
]
