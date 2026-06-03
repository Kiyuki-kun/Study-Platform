from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    ProgressViewSet, LearningActivityViewSet,
    SubjectProgressViewSet, AchievementViewSet
)

router = DefaultRouter()
router.register(r'progress', ProgressViewSet, basename='progress')
router.register(r'activities', LearningActivityViewSet, basename='activity')
router.register(r'subject-progress', SubjectProgressViewSet, basename='subject-progress')
router.register(r'achievements', AchievementViewSet, basename='achievement')

urlpatterns = [
    path('', include(router.urls)),
]
