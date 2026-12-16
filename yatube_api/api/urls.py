from django.urls import include, path

from rest_framework.authtoken import views as auth_views
from rest_framework.routers import DefaultRouter

from .views import CommentViewSet, GroupViewSet, PostViewSet

router = DefaultRouter()

router.register(r'groups', GroupViewSet, basename='groups')

router.register(r'posts', PostViewSet, basename='posts')

router.register(
    r'posts/(?P<post_id>\d+)/comments',
    CommentViewSet,
    basename='comments')

urlpatterns = [
    path('api-token-auth/', auth_views.obtain_auth_token),
    path('', include(router.urls)),
]
