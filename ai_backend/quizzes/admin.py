from django.contrib import admin
from .models import Quiz, Question, QuestionOption, QuizResponse, StudentAnswer


@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'subject', 'is_published', 'created_at']
    list_filter = ['is_published', 'subject', 'created_at']
    search_fields = ['title', 'description', 'author__username']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ['quiz', 'order', 'question_type', 'points']
    list_filter = ['question_type', 'quiz']
    search_fields = ['question_text', 'quiz__title']


@admin.register(QuestionOption)
class QuestionOptionAdmin(admin.ModelAdmin):
    list_display = ['question', 'order', 'text', 'is_correct']
    list_filter = ['is_correct', 'question__quiz']
    search_fields = ['text', 'question__question_text']


@admin.register(QuizResponse)
class QuizResponseAdmin(admin.ModelAdmin):
    list_display = ['student', 'quiz', 'score', 'percentage', 'is_passed', 'submitted_at']
    list_filter = ['is_passed', 'submitted_at']
    search_fields = ['student__username', 'quiz__title']
    readonly_fields = ['started_at', 'submitted_at']


@admin.register(StudentAnswer)
class StudentAnswerAdmin(admin.ModelAdmin):
    list_display = ['quiz_response', 'question', 'is_correct', 'points_earned']
    list_filter = ['is_correct', 'answered_at']
    search_fields = ['quiz_response__student__username', 'question__question_text']
