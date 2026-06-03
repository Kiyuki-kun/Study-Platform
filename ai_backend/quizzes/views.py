from rest_framework import viewsets, permissions, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils import timezone
from datetime import timedelta
from .models import Quiz, Question, QuizResponse, StudentAnswer, QuestionOption
from .serializers import (
    QuizDetailSerializer, QuizListSerializer, QuizResponseSerializer,
    QuizSubmissionSerializer, StudentAnswerSerializer
)


class IsTeacher(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user and request.user.role == 'teacher'


class IsStudent(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user and request.user.role == 'student'


class QuizViewSet(viewsets.ModelViewSet):
    """CRUD operations for quizzes"""
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['title', 'description', 'subject']
    ordering_fields = ['created_at', 'title']
    ordering = ['-created_at']
    
    def get_serializer_class(self):
        if self.action == 'list':
            return QuizListSerializer
        return QuizDetailSerializer
    
    def get_queryset(self):
        """Filter quizzes based on user role"""
        user = self.request.user
        if user.role == 'teacher':
            # Teachers see only their own quizzes
            return Quiz.objects.filter(author=user)
        else:
            # Students see only published quizzes
            return Quiz.objects.filter(is_published=True)
    
    def perform_create(self, serializer):
        """Create quiz and associate with current teacher"""
        if self.request.user.role != 'teacher':
            raise permissions.PermissionDenied("Only teachers can create quizzes")
        serializer.save(author=self.request.user)
    
    def perform_update(self, serializer):
        """Only quiz author can update"""
        quiz = self.get_object()
        if quiz.author != self.request.user:
            raise permissions.PermissionDenied("You can only edit your own quizzes")
        serializer.save()
    
    def perform_destroy(self, instance):
        """Only quiz author can delete"""
        if instance.author != self.request.user:
            raise permissions.PermissionDenied("You can only delete your own quizzes")
        instance.delete()
    
    @action(detail=True, methods=['post'], permission_classes=[permissions.IsAuthenticated])
    def start(self, request, pk=None):
        """Start a quiz attempt"""
        quiz = self.get_object()
        
        if request.user.role != 'student':
            return Response(
                {'error': 'Only students can take quizzes'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        # Check attempt limit
        attempt_count = QuizResponse.objects.filter(
            student=request.user,
            quiz=quiz
        ).count()
        
        if attempt_count >= quiz.max_attempts:
            return Response(
                {'error': f'Maximum attempts ({quiz.max_attempts}) reached'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Create new quiz response
        attempt_number = attempt_count + 1
        quiz_response = QuizResponse.objects.create(
            student=request.user,
            quiz=quiz,
            attempt_number=attempt_number
        )
        
        serializer = QuizResponseSerializer(quiz_response)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    @action(detail=True, methods=['post'], permission_classes=[permissions.IsAuthenticated])
    def submit(self, request, pk=None):
        """Submit quiz answers"""
        quiz = self.get_object()
        quiz_response_id = request.data.get('quiz_response_id')
        
        try:
            quiz_response = QuizResponse.objects.get(id=quiz_response_id, quiz=quiz)
        except QuizResponse.DoesNotExist:
            return Response({'error': 'Quiz response not found'}, status=status.HTTP_404_NOT_FOUND)
        
        if quiz_response.submitted_at:
            return Response(
                {'error': 'Quiz already submitted'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Process answers
        answers_data = request.data.get('answers', [])
        total_score = 0
        
        for answer_data in answers_data:
            try:
                question_id = answer_data.get('question_id')
                question = Question.objects.get(id=question_id, quiz=quiz)
                
                student_answer = StudentAnswer.objects.create(
                    quiz_response=quiz_response,
                    question=question
                )
                
                # Score based on question type
                if question.question_type == 'short_answer':
                    student_answer.text_answer = answer_data.get('text_answer', '')
                    student_answer.save()
                else:
                    # Multiple choice or true/false
                    selected_option_id = answer_data.get('selected_option_id')
                    if selected_option_id:
                        selected_option = QuestionOption.objects.get(id=selected_option_id)
                        student_answer.selected_option = selected_option
                        
                        if selected_option.is_correct:
                            student_answer.is_correct = True
                            student_answer.points_earned = question.points
                            total_score += question.points
                        
                        student_answer.save()
            
            except Exception as e:
                return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        
        # Update quiz response
        quiz_response.submitted_at = timezone.now()
        quiz_response.score = total_score
        quiz_response.percentage = quiz.calculate_percentage(total_score)
        quiz_response.is_passed = quiz_response.percentage >= quiz.passing_score
        quiz_response.save()
        
        serializer = QuizResponseSerializer(quiz_response)
        return Response(serializer.data)
    
    @action(detail=True, methods=['get'], permission_classes=[permissions.IsAuthenticated])
    def my_results(self, request, pk=None):
        """Get student's results for a quiz"""
        quiz = self.get_object()
        responses = QuizResponse.objects.filter(
            student=request.user,
            quiz=quiz
        )
        
        serializer = QuizResponseSerializer(responses, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'], permission_classes=[permissions.IsAuthenticated])
    def by_subject(self, request):
        """Filter quizzes by subject"""
        subject = request.query_params.get('subject')
        if not subject:
            return Response({'error': 'subject parameter required'}, status=status.HTTP_400_BAD_REQUEST)
        
        quizzes = self.get_queryset().filter(subject__icontains=subject)
        serializer = self.get_serializer(quizzes, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'], permission_classes=[permissions.IsAuthenticated])
    def publish(self, request, pk=None):
        """Publish/unpublish quiz (author only)"""
        quiz = self.get_object()
        if quiz.author != request.user:
            raise permissions.PermissionDenied("You can only publish your own quizzes")
        
        quiz.is_published = not quiz.is_published
        quiz.save()
        return Response({'id': quiz.id, 'is_published': quiz.is_published})
