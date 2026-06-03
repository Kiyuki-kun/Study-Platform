from datetime import timezone

from rest_framework import viewsets, permissions, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Q, Avg
from .models import StudentProgress, LearningActivity, SubjectProgress, Achievement
from .serializers import (
    StudentProgressSerializer, LearningActivitySerializer,
    SubjectProgressSerializer, AchievementSerializer, DashboardSerializer
)


class ProgressViewSet(viewsets.ReadOnlyModelViewSet):
    """Get student progress information"""
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        """Get progress data for current user"""
        return StudentProgress.objects.filter(student=self.request.user)
    
    def get_serializer_class(self):
        if self.action == 'list':
            return StudentProgressSerializer
        return StudentProgressSerializer
    
    @action(detail=False, methods=['get'])
    def my_progress(self, request):
        """Get current user's progress"""
        try:
            progress = StudentProgress.objects.get(student=request.user)
            serializer = StudentProgressSerializer(progress)
            return Response(serializer.data)
        except StudentProgress.DoesNotExist:
            return Response({'error': 'Progress not found'}, status=status.HTTP_404_NOT_FOUND)
    
    @action(detail=False, methods=['get'])
    def dashboard(self, request):
        """Get comprehensive dashboard data"""
        try:
            progress = StudentProgress.objects.get(student=request.user)
            recent_activities = LearningActivity.objects.filter(
                student=request.user
            )[:10]
            subject_progress = SubjectProgress.objects.filter(student=request.user)
            achievements = Achievement.objects.filter(student=request.user)
            
            data = {
                'progress': progress,
                'recent_activities': recent_activities,
                'subject_progress': subject_progress,
                'achievements': achievements,
            }
            
            serializer = DashboardSerializer(data)
            return Response(serializer.data)
        except StudentProgress.DoesNotExist:
            return Response({'error': 'Progress not found'}, status=status.HTTP_404_NOT_FOUND)


class LearningActivityViewSet(viewsets.ReadOnlyModelViewSet):
    """View learning activities"""
    serializer_class = LearningActivitySerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [filters.OrderingFilter, filters.SearchFilter]
    ordering = ['-timestamp']
    ordering_fields = ['timestamp', 'activity_type']
    search_fields = ['activity_type', 'resource_name']
    
    def get_queryset(self):
        """Get activities for current user"""
        return LearningActivity.objects.filter(student=self.request.user)
    
    @action(detail=False, methods=['get'])
    def by_type(self, request):
        """Filter activities by type"""
        activity_type = request.query_params.get('type')
        if not activity_type:
            return Response({'error': 'type parameter required'}, status=status.HTTP_400_BAD_REQUEST)
        
        activities = self.get_queryset().filter(activity_type=activity_type)
        serializer = self.get_serializer(activities, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def weekly_summary(self, request):
        """Get weekly activity summary"""
        from django.utils import timezone
        from datetime import timedelta
        
        week_ago = timezone.now() - timedelta(days=7)
        activities = self.get_queryset().filter(timestamp__gte=week_ago)
        
        # Group by activity type
        summary = {}
        for activity_type, _ in LearningActivity.ACTIVITY_TYPES:
            count = activities.filter(activity_type=activity_type).count()
            if count > 0:
                summary[activity_type] = count
        
        return Response(summary)
    
    @action(detail=False, methods=['post'])
    def log_activity(self, request):
        """Log a new learning activity"""
        serializer = LearningActivitySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(student=request.user)
            
            # Update student progress
            progress, _ = StudentProgress.objects.get_or_create(student=request.user)
            progress.last_activity = timezone.now()
            
            activity_type = request.data.get('activity_type')
            if activity_type == 'material_viewed':
                progress.total_materials_viewed += 1
            elif activity_type == 'quiz_submitted':
                progress.total_quizzes_taken += 1
            elif activity_type == 'quiz_passed':
                progress.total_quizzes_passed += 1
            
            progress.save()
            
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class SubjectProgressViewSet(viewsets.ReadOnlyModelViewSet):
    """View progress by subject"""
    serializer_class = SubjectProgressSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['subject']
    ordering = ['-last_studied']
    
    def get_queryset(self):
        """Get subject progress for current user"""
        return SubjectProgress.objects.filter(student=self.request.user)
    
    @action(detail=False, methods=['get'])
    def strongest_subject(self, request):
        """Get student's strongest subject"""
        subject = self.get_queryset().order_by('-average_score').first()
        if subject:
            serializer = self.get_serializer(subject)
            return Response(serializer.data)
        return Response({'error': 'No subject progress yet'}, status=status.HTTP_404_NOT_FOUND)
    
    @action(detail=False, methods=['get'])
    def weakest_subject(self, request):
        """Get student's weakest subject"""
        subject = self.get_queryset().order_by('average_score').first()
        if subject:
            serializer = self.get_serializer(subject)
            return Response(serializer.data)
        return Response({'error': 'No subject progress yet'}, status=status.HTTP_404_NOT_FOUND)


class AchievementViewSet(viewsets.ReadOnlyModelViewSet):
    """View achievements and badges"""
    serializer_class = AchievementSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [filters.OrderingFilter]
    ordering = ['-earned_at']
    
    def get_queryset(self):
        """Get achievements for current user"""
        return Achievement.objects.filter(student=self.request.user)
