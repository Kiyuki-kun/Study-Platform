from django.contrib import admin
from .models import Subject, StudyMaterial, Tag, StudentBookmark


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_at']
    search_fields = ['name']


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ['name']
    search_fields = ['name']


@admin.register(StudyMaterial)
class StudyMaterialAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'subject', 'difficulty', 'is_published', 'views_count', 'created_at']
    list_filter = ['is_published', 'difficulty', 'subject', 'created_at']
    search_fields = ['title', 'description', 'author__username']
    readonly_fields = ['views_count', 'created_at', 'updated_at']
    fieldsets = (
        ('Basic Info', {
            'fields': ('title', 'description', 'content')
        }),
        ('Metadata', {
            'fields': ('author', 'subject', 'difficulty', 'tags')
        }),
        ('Publication', {
            'fields': ('is_published', 'views_count')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(StudentBookmark)
class StudentBookmarkAdmin(admin.ModelAdmin):
    list_display = ['student', 'material', 'created_at']
    list_filter = ['created_at']
    search_fields = ['student__username', 'material__title']
