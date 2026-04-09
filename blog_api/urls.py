"""
URL configuration for blog_api project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.urls import path
from .views import (
    AuthorAPIView,
    CommentAPIView,
    PostListCreateView,
    PostDetailView,
    AuthorViewSet,
    PostViewSet
)

author_list = AuthorViewSet.as_view({
    'get': 'list',
    'post': 'create'
})

author_detail = AuthorViewSet.as_view({
    'get': 'retrieve',
    'put': 'update',
    'delete': 'destroy'
})

post_list = PostViewSet.as_view({
    'get': 'list',
    'post': 'create'
})

post_detail = PostViewSet.as_view({
    'get': 'retrieve',
    'put': 'update',
    'delete': 'destroy'
})

urlpatterns = [
    # APIView
    path('authors/', AuthorAPIView.as_view()),
    path('comments/', CommentAPIView.as_view()),
    path('comments/<int:pk>/', CommentAPIView.as_view()),

    # GenericAPIView
    path('posts/', PostListCreateView.as_view()),
    path('posts/<int:pk>/', PostDetailView.as_view()),

    # ModelViewSet (manual)
    path('viewset/authors/', author_list),
    path('viewset/authors/<int:pk>/', author_detail),

    path('viewset/posts/', post_list),
    path('viewset/posts/<int:pk>/', post_detail),
]


from rest_framework.routers import DefaultRouter
from .views import AuthorViewSet, PostViewSet

router = DefaultRouter()
router.register('authors', AuthorViewSet)
router.register('posts', PostViewSet)

urlpatterns = router.urls