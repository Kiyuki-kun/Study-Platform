from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    SubjectViewSet, StudyMaterialViewSet, TagViewSet, StudentBookmarkViewSet
)

router = DefaultRouter()
router.register(r'subjects', SubjectViewSet, basename='subject')
router.register(r'materials', StudyMaterialViewSet, basename='material')
router.register(r'tags', TagViewSet, basename='tag')
router.register(r'bookmarks', StudentBookmarkViewSet, basename='bookmark')

urlpatterns = [
    path('', include(router.urls)),
]
