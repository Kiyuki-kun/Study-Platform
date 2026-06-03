from rest_framework import serializers
from .models import Quiz, Question, QuestionOption, QuizResponse, StudentAnswer


class QuestionOptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = QuestionOption
        fields = ['id', 'text', 'order']
    
    def to_representation(self, instance):
        ret = super().to_representation(instance)
        request = self.context.get('request')
        
        # Only show if correct answer if quiz is completed or context says to show
        if request and hasattr(request, 'show_answers') and request.show_answers:
            ret['is_correct'] = instance.is_correct
        
        return ret


class QuestionSerializer(serializers.ModelSerializer):
    options = QuestionOptionSerializer(source='options', many=True, read_only=True)
    option_ids = serializers.PrimaryKeyRelatedField(
        queryset=QuestionOption.objects.all(),
        write_only=True,
        many=True,
        source='options'
    )
    
    class Meta:
        model = Question
        fields = ['id', 'question_text', 'question_type', 'points', 'order', 'explanation', 'options', 'option_ids']
        read_only_fields = ['explanation']  # Only shown after submission
    
    def create(self, validated_data):
        return super().create(validated_data)


class QuizDetailSerializer(serializers.ModelSerializer):
    author_name = serializers.CharField(source='author.username', read_only=True)
    questions = QuestionSerializer(many=True, read_only=True)
    total_points = serializers.SerializerMethodField()
    user_attempts = serializers.SerializerMethodField()
    
    class Meta:
        model = Quiz
        fields = [
            'id', 'title', 'description', 'author', 'author_name', 'subject',
            'duration_minutes', 'max_attempts', 'passing_score', 'show_answers',
            'shuffle_questions', 'is_published', 'created_at', 'updated_at',
            'questions', 'total_points', 'user_attempts'
        ]
    
    def get_total_points(self, obj):
        return obj.get_total_points()
    
    def get_user_attempts(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return QuizResponse.objects.filter(
                student=request.user,
                quiz=obj
            ).count()
        return 0


class QuizListSerializer(serializers.ModelSerializer):
    author_name = serializers.CharField(source='author.username', read_only=True)
    total_points = serializers.SerializerMethodField()
    
    class Meta:
        model = Quiz
        fields = [
            'id', 'title', 'description', 'author_name', 'subject',
            'duration_minutes', 'max_attempts', 'passing_score',
            'is_published', 'created_at', 'total_points'
        ]
    
    def get_total_points(self, obj):
        return obj.get_total_points()


class StudentAnswerSerializer(serializers.ModelSerializer):
    question_text = serializers.CharField(source='question.question_text', read_only=True)
    correct_answer = serializers.SerializerMethodField()
    
    class Meta:
        model = StudentAnswer
        fields = ['id', 'question', 'question_text', 'selected_option', 'text_answer', 'is_correct', 'points_earned', 'correct_answer']
    
    def get_correct_answer(self, obj):
        """Get the correct answer after quiz submission"""
        if obj.question.question_type in ['multiple_choice', 'true_false']:
            correct_option = obj.question.options.filter(is_correct=True).first()
            if correct_option:
                return QuestionOptionSerializer(correct_option).data
        return None


class QuizResponseSerializer(serializers.ModelSerializer):
    answers = StudentAnswerSerializer(many=True, read_only=True)
    quiz_title = serializers.CharField(source='quiz.title', read_only=True)
    
    class Meta:
        model = QuizResponse
        fields = [
            'id', 'quiz', 'quiz_title', 'started_at', 'submitted_at', 'score',
            'percentage', 'is_passed', 'attempt_number', 'answers'
        ]
        read_only_fields = ['started_at', 'submitted_at', 'score', 'percentage', 'is_passed']


class QuizSubmissionSerializer(serializers.Serializer):
    """Serializer for quiz submission"""
    answers = serializers.ListField(
        child=serializers.DictField(
            child=serializers.CharField(),
            help_text="Format: {'question_id': '1', 'selected_option_id': '5'} or {'question_id': '1', 'text_answer': 'answer text'}"
        )
    )
