from django.db import models
from django.contrib.auth import get_user_model
from django.utils import timezone
from datetime import timedelta

User = get_user_model()


class StudentProgress(models.Model):
    """Track overall student progress"""
    student = models.OneToOneField(User, on_delete=models.CASCADE, related_name='progress')
    total_study_hours = models.FloatField(default=0)
    total_materials_viewed = models.IntegerField(default=0)
    total_quizzes_taken = models.IntegerField(default=0)
    total_quizzes_passed = models.IntegerField(default=0)
    average_quiz_score = models.FloatField(default=0)
    current_streak_days = models.IntegerField(default=0)
    longest_streak_days = models.IntegerField(default=0)
    last_activity = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name_plural = "Student Progress"
    
    def __str__(self):
        return f"{self.student.username}'s Progress"
    
    def update_streak(self):
        """Update study streak based on last activity"""
        if self.last_activity is None:
            self.current_streak_days = 0
            return
        
        today = timezone.now().date()
        last_activity_date = self.last_activity.date()
        
        if last_activity_date == today:
            # Already counted today
            pass
        elif (today - timedelta(days=1)) == last_activity_date:
            # Consecutive day
            self.current_streak_days += 1
            if self.current_streak_days > self.longest_streak_days:
                self.longest_streak_days = self.current_streak_days
        else:
            # Streak broken
            if self.current_streak_days > self.longest_streak_days:
                self.longest_streak_days = self.current_streak_days
            self.current_streak_days = 1
        
        self.save()
    
    def get_pass_rate(self):
        """Calculate quiz pass rate percentage"""
        if self.total_quizzes_taken == 0:
            return 0
        return (self.total_quizzes_passed / self.total_quizzes_taken) * 100


class LearningActivity(models.Model):
    """Track individual learning activities"""
    ACTIVITY_TYPES = [
        ('material_viewed', 'Material Viewed'),
        ('material_bookmarked', 'Material Bookmarked'),
        ('quiz_started', 'Quiz Started'),
        ('quiz_submitted', 'Quiz Submitted'),
        ('quiz_passed', 'Quiz Passed'),
        ('quiz_failed', 'Quiz Failed'),
    ]
    
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='activities')
    activity_type = models.CharField(max_length=20, choices=ACTIVITY_TYPES)
    resource_type = models.CharField(
        max_length=20,
        choices=[('material', 'Study Material'), ('quiz', 'Quiz')],
        default='material'
    )
    resource_id = models.IntegerField()
    resource_name = models.CharField(max_length=255, blank=True)
    duration_minutes = models.IntegerField(null=True, blank=True)
    score = models.IntegerField(null=True, blank=True)
    notes = models.TextField(blank=True, null=True)
    timestamp = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-timestamp']
        indexes = [
            models.Index(fields=['student', '-timestamp']),
            models.Index(fields=['activity_type']),
        ]
    
    def __str__(self):
        return f"{self.student.username} - {self.get_activity_type_display()}"


class SubjectProgress(models.Model):
    """Track progress by subject"""
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='subject_progress')
    subject = models.CharField(max_length=100)
    materials_viewed = models.IntegerField(default=0)
    quizzes_taken = models.IntegerField(default=0)
    quizzes_passed = models.IntegerField(default=0)
    average_score = models.FloatField(default=0)
    total_study_hours = models.FloatField(default=0)
    last_studied = models.DateTimeField(null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ('student', 'subject')
        verbose_name_plural = "Subject Progress"
        ordering = ['-last_studied']
    
    def __str__(self):
        return f"{self.student.username} - {self.subject}"


class Achievement(models.Model):
    """Badges and achievements earned by students"""
    ACHIEVEMENT_TYPES = [
        ('quiz_master', 'Quiz Master - 10 quizzes completed'),
        ('high_scorer', 'High Scorer - 80%+ average'),
        ('consistent_learner', 'Consistent Learner - 7 day streak'),
        ('material_explorer', 'Material Explorer - 25 materials viewed'),
        ('perfect_quiz', 'Perfect Quiz - 100% on a quiz'),
    ]
    
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='achievements')
    achievement_type = models.CharField(max_length=50, choices=ACHIEVEMENT_TYPES)
    title = models.CharField(max_length=255)
    description = models.TextField()
    earned_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ('student', 'achievement_type')
        ordering = ['-earned_at']
    
    def __str__(self):
        return f"{self.student.username} - {self.title}"
