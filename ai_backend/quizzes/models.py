from django.db import models
from django.contrib.auth import get_user_model
from django.core.validators import MinValueValidator, MaxValueValidator

User = get_user_model()


class Quiz(models.Model):
    """Quiz/Assessment created by teachers"""
    title = models.CharField(max_length=255)
    description = models.TextField()
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='quizzes')
    subject = models.CharField(max_length=100)
    duration_minutes = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(480)])
    max_attempts = models.IntegerField(default=1, validators=[MinValueValidator(1)])
    passing_score = models.IntegerField(
        default=70,
        validators=[MinValueValidator(0), MaxValueValidator(100)]
    )
    show_answers = models.BooleanField(default=True, help_text="Show correct answers after submission")
    shuffle_questions = models.BooleanField(default=False)
    is_published = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title
    
    def get_total_points(self):
        """Calculate total points for quiz"""
        return sum(q.points for q in self.questions.all())
    
    def calculate_percentage(self, score):
        """Calculate percentage score"""
        total = self.get_total_points()
        if total == 0:
            return 0
        return (score / total) * 100


class Question(models.Model):
    """Questions in a quiz"""
    QUESTION_TYPES = [
        ('multiple_choice', 'Multiple Choice'),
        ('true_false', 'True/False'),
        ('short_answer', 'Short Answer'),
    ]
    
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE, related_name='questions')
    question_text = models.TextField()
    question_type = models.CharField(max_length=20, choices=QUESTION_TYPES)
    points = models.IntegerField(default=1, validators=[MinValueValidator(1)])
    order = models.IntegerField()
    explanation = models.TextField(blank=True, null=True, help_text="Explanation shown after quiz")
    
    class Meta:
        ordering = ['order']
        unique_together = ('quiz', 'order')
    
    def __str__(self):
        return f"{self.quiz.title} - Q{self.order}"


class QuestionOption(models.Model):
    """Answer options for multiple choice/true false questions"""
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='options')
    text = models.TextField()
    is_correct = models.BooleanField(default=False)
    order = models.IntegerField()
    
    class Meta:
        ordering = ['order']
        unique_together = ('question', 'order')
    
    def __str__(self):
        return self.text


class QuizResponse(models.Model):
    """Student's quiz attempt"""
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='quiz_responses')
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE, related_name='responses')
    started_at = models.DateTimeField(auto_now_add=True)
    submitted_at = models.DateTimeField(null=True, blank=True)
    score = models.IntegerField(null=True, blank=True)
    percentage = models.FloatField(null=True, blank=True)
    is_passed = models.BooleanField(default=False)
    attempt_number = models.IntegerField(default=1)
    
    class Meta:
        ordering = ['-submitted_at', '-started_at']
        unique_together = ('student', 'quiz', 'attempt_number')
    
    def __str__(self):
        return f"{self.student.username} - {self.quiz.title} (Attempt {self.attempt_number})"
    
    def is_completed(self):
        """Check if quiz response is completed"""
        return self.submitted_at is not None


class StudentAnswer(models.Model):
    """Individual student answer to a question"""
    quiz_response = models.ForeignKey(QuizResponse, on_delete=models.CASCADE, related_name='answers')
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    selected_option = models.ForeignKey(
        QuestionOption, on_delete=models.SET_NULL, null=True, blank=True, related_name='student_selections'
    )
    text_answer = models.TextField(blank=True, null=True)  # For short answer questions
    is_correct = models.BooleanField(default=False)
    points_earned = models.IntegerField(default=0)
    answered_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['question__order']
        unique_together = ('quiz_response', 'question')
    
    def __str__(self):
        return f"{self.quiz_response} - Q{self.question.order}"
