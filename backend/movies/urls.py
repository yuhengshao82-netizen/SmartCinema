from django.urls import path,include
from .views import CategoryViewSet,MovieViewSet,DirectorViewSet,ActorViewSet
from rest_framework.routers import DefaultRouter
from . import views
router = DefaultRouter()
router.register(r'movies',MovieViewSet)
router.register(r'categories',CategoryViewSet)
router.register(r'directors',DirectorViewSet)
router.register(r'actors',ActorViewSet)
router.register(r'comments', views.CommentViewSet)
urlpatterns = [
    path('',include(router.urls)),
    path('api-token-auth/', views.CustomAuthToken.as_view()),
]