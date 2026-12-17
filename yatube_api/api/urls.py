from django.urls import include, path

from rest_framework.authtoken import views as auth_views
from rest_framework.routers import DefaultRouter

from .views import CommentViewSet, GroupViewSet, PostViewSet

router_v1 = DefaultRouter()

router_v1.register('groups', GroupViewSet, basename='groups')

router_v1.register(r'posts', PostViewSet, basename='posts')

router_v1.register(
    r'posts/(?P<post_id>\d+)/comments',
    CommentViewSet,
    basename='comments')

urlpatterns = [
    path('api-token-auth/', auth_views.obtain_auth_token),
    path('', include(router_v1.urls)),
]

# При появлении v2 достаточно добавить в корневой urls.py
# строку path('api/v2/', include('api.urls_v2'))
# (или второй роутер router_v2 в api/urls.py,
# если версии живут в одном модуле) —
# существующие маршруты v1 при этом не меняются.
