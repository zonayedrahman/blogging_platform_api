# urls.py
from django.urls import path
from .views import PostCreateListAPIView, PostDetailAPIView

urlpatterns = [
    path('posts/', PostCreateListAPIView.as_view(), name='post-list-create'),
    path('posts/<int:id>/', PostDetailAPIView.as_view(), name='post-detail'),
]
