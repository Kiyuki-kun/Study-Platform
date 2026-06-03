from rest_framework import serializers
from .models import StudentProgress, LearningActivity, SubjectProgress, Achievement


class LearningActivitySerializer(serializers.ModelSerializer):
    activity_display = serializers.CharField(source='get_activity_type_display', read_only=True)
    
    class Meta:
        model = LearningActivity
        fields = [
            'id', 'activity_type', 'activity_display', 'resource_type', 'resource_id',
            'resource_name', 'duration_minutes', 'score', 'notes', 'timestamp'
        ]


class SubjectProgressSerializer(serializers.ModelSerializer):
    pass_rate = serializers.SerializerMethodField()
    
    class Meta:
        model = SubjectProgress
        fields = [
            'id', 'subject', 'materials_viewed', 'quizzes_taken', 'quizzes_passed',
            'average_score', 'total_study_hours', 'last_studied', 'pass_rate'
        ]
    
    def get_pass_rate(self, obj):
        if obj.quizzes_taken == 0:
            return 0
        return (obj.quizzes_passed / obj.quizzes_taken) * 100


class AchievementSerializer(serializers.ModelSerializer):
    achievement_display = serializers.CharField(source='get_achievement_type_display', read_only=True)
    
    class Meta:
        model = Achievement
        fields = ['id', 'achievement_type', 'achievement_display', 'title', 'description', 'earned_at']


class StudentProgressSerializer(serializers.ModelSerializer):
    pass_rate = serializers.SerializerMethodField()
    student_name = serializers.CharField(source='student.username', read_only=True)
    
    class Meta:
        model = StudentProgress
        fields = [
            'id', 'student', 'student_name', 'total_study_hours', 'total_materials_viewed',
            'total_quizzes_taken', 'total_quizzes_passed', 'average_quiz_score',
            'current_streak_days', 'longest_streak_days', 'last_activity',
            'pass_rate', 'created_at', 'updated_at'
        ]
        read_only_fields = [
            'total_study_hours', 'total_materials_viewed', 'total_quizzes_taken',
            'total_quizzes_passed', 'average_quiz_score', 'last_activity', 'created_at', 'updated_at'
        ]
    
    def get_pass_rate(self, obj):
        return obj.get_pass_rate()


class DashboardSerializer(serializers.Serializer):
    """Serializer for student dashboard overview"""
    progress = StudentProgressSerializer()
    recent_activities = LearningActivitySerializer(many=True)
    subject_progress = SubjectProgressSerializer(many=True)
    achievements = AchievementSerializer(many=True)
    stats = serializers.SerializerMethodField()
    
    def get_stats(self, obj):
        progress = obj.get('progress')
        return {
            'this_week_hours': 0,  # Could calculate from activities
            'materials_to_review': 0,  # Could fetch pending materials
            'next_quiz': None,  # Could fetch next scheduled quiz
        }
