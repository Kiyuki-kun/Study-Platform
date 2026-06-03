from django.contrib import admin
from .models import StudentProgress, LearningActivity, SubjectProgress, Achievement


@admin.register(StudentProgress)
class StudentProgressAdmin(admin.ModelAdmin):
    list_display = ['student', 'total_study_hours', 'total_quizzes_taken', 'current_streak_days', 'last_activity']
    search_fields = ['student__username']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(LearningActivity)
class LearningActivityAdmin(admin.ModelAdmin):
    list_display = ['student', 'activity_type', 'resource_type', 'timestamp']
    list_filter = ['activity_type', 'resource_type', 'timestamp']
    search_fields = ['student__username', 'resource_name']
    readonly_fields = ['timestamp']


@admin.register(SubjectProgress)
class SubjectProgressAdmin(admin.ModelAdmin):
    list_display = ['student', 'subject', 'quizzes_taken', 'average_score', 'last_studied']
    list_filter = ['subject', 'last_studied']
    search_fields = ['student__username', 'subject']
    readonly_fields = ['updated_at']


@admin.register(Achievement)
class AchievementAdmin(admin.ModelAdmin):
    list_display = ['student', 'achievement_type', 'earned_at']
    list_filter = ['achievement_type', 'earned_at']
    search_fields = ['student__username', 'title']
    readonly_fields = ['earned_at']
