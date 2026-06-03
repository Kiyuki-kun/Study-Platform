from rest_framework import serializers
from .models import Subject, StudyMaterial, Tag, StudentBookmark


class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ['id', 'name']


class SubjectSerializer(serializers.ModelSerializer):
    materials_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Subject
        fields = ['id', 'name', 'description', 'created_at', 'materials_count']
    
    def get_materials_count(self, obj):
        return obj.materials.filter(is_published=True).count()


class StudyMaterialSerializer(serializers.ModelSerializer):
    author_name = serializers.CharField(source='author.username', read_only=True)
    subject_name = serializers.CharField(source='subject.name', read_only=True)
    tags = TagSerializer(many=True, read_only=True)
    tag_ids = serializers.PrimaryKeyRelatedField(
        queryset=Tag.objects.all(),
        write_only=True,
        many=True,
        source='tags'
    )
    is_bookmarked = serializers.SerializerMethodField()
    
    class Meta:
        model = StudyMaterial
        fields = [
            'id', 'title', 'description', 'content', 'author', 'author_name',
            'subject', 'subject_name', 'difficulty', 'tags', 'tag_ids',
            'is_published', 'created_at', 'updated_at', 'views_count', 'is_bookmarked'
        ]
        read_only_fields = ['created_at', 'updated_at', 'views_count', 'author']
    
    def get_is_bookmarked(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return StudentBookmark.objects.filter(
                student=request.user, material=obj
            ).exists()
        return False
    
    def create(self, validated_data):
        validated_data['author'] = self.context['request'].user
        return super().create(validated_data)


class StudyMaterialListSerializer(StudyMaterialSerializer):
    """Simplified serializer for list views"""
    class Meta(StudyMaterialSerializer.Meta):
        fields = [
            'id', 'title', 'description', 'author_name',
            'subject_name', 'difficulty', 'created_at', 'views_count', 'is_bookmarked'
        ]


class StudentBookmarkSerializer(serializers.ModelSerializer):
    material = StudyMaterialListSerializer(read_only=True)
    material_id = serializers.IntegerField(write_only=True)
    
    class Meta:
        model = StudentBookmark
        fields = ['id', 'material', 'material_id', 'created_at']
        read_only_fields = ['created_at']
    
    def create(self, validated_data):
        validated_data['student'] = self.context['request'].user
        return super().create(validated_data)
