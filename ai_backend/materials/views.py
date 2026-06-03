from rest_framework import viewsets, permissions, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Q
from .models import Subject, StudyMaterial, Tag, StudentBookmark
from .serializers import (
    SubjectSerializer, StudyMaterialSerializer, StudyMaterialListSerializer,
    TagSerializer, StudentBookmarkSerializer
)


class SubjectViewSet(viewsets.ReadOnlyModelViewSet):
    """View subjects"""
    queryset = Subject.objects.all()
    serializer_class = SubjectSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [filters.SearchFilter]
    search_fields = ['name', 'description']


class TagViewSet(viewsets.ReadOnlyModelViewSet):
    """View available tags"""
    queryset = Tag.objects.all()
    serializer_class = TagSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [filters.SearchFilter]
    search_fields = ['name']


class StudyMaterialViewSet(viewsets.ModelViewSet):
    """CRUD operations for study materials"""
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['title', 'description', 'content', 'subject__name']
    ordering_fields = ['created_at', 'views_count', 'title']
    ordering = ['-created_at']
    
    def get_serializer_class(self):
        if self.action == 'list':
            return StudyMaterialListSerializer
        return StudyMaterialSerializer
    
    def get_queryset(self):
        """
        Filter materials based on user role and permissions
        - Students: See only published materials
        - Teachers: See their own materials (published and draft)
        """
        user = self.request.user
        if user.role == 'teacher':
            return StudyMaterial.objects.filter(author=user)
        else:
            return StudyMaterial.objects.filter(is_published=True)
    
    def perform_create(self, serializer):
        """Create material and associate with current teacher"""
        if self.request.user.role != 'teacher':
            raise permissions.PermissionDenied("Only teachers can create materials")
        serializer.save(author=self.request.user)
    
    def perform_update(self, serializer):
        """Only material author can update"""
        material = self.get_object()
        if material.author != self.request.user:
            raise permissions.PermissionDenied("You can only edit your own materials")
        serializer.save()
    
    def perform_destroy(self, instance):
        """Only material author can delete"""
        if instance.author != self.request.user:
            raise permissions.PermissionDenied("You can only delete your own materials")
        instance.delete()
    
    @action(detail=True, methods=['post'], permission_classes=[permissions.IsAuthenticated])
    def view(self, request, pk=None):
        """Increment view count"""
        material = self.get_object()
        material.increment_views()
        return Response({'views_count': material.views_count})
    
    @action(detail=False, methods=['get'], permission_classes=[permissions.IsAuthenticated])
    def my_materials(self, request):
        """Get materials created by current teacher"""
        if request.user.role != 'teacher':
            return Response(
                {'error': 'Only teachers can view their materials'},
                status=status.HTTP_403_FORBIDDEN
            )
        materials = StudyMaterial.objects.filter(author=request.user)
        page = self.paginate_queryset(materials)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        serializer = self.get_serializer(materials, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'], permission_classes=[permissions.IsAuthenticated])
    def publish(self, request, pk=None):
        """Publish/unpublish material (author only)"""
        material = self.get_object()
        if material.author != request.user:
            raise permissions.PermissionDenied("You can only publish your own materials")
        
        material.is_published = not material.is_published
        material.save()
        return Response({
            'id': material.id,
            'is_published': material.is_published
        })
    
    @action(detail=False, methods=['get'], permission_classes=[permissions.IsAuthenticated])
    def by_subject(self, request):
        """Filter materials by subject"""
        subject_id = request.query_params.get('subject_id')
        if not subject_id:
            return Response({'error': 'subject_id parameter required'}, status=status.HTTP_400_BAD_REQUEST)
        
        materials = self.get_queryset().filter(subject_id=subject_id)
        page = self.paginate_queryset(materials)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        serializer = self.get_serializer(materials, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'], permission_classes=[permissions.IsAuthenticated])
    def by_difficulty(self, request):
        """Filter materials by difficulty level"""
        difficulty = request.query_params.get('difficulty')
        if not difficulty:
            return Response(
                {'error': 'difficulty parameter required (beginner/intermediate/advanced)'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        materials = self.get_queryset().filter(difficulty=difficulty)
        page = self.paginate_queryset(materials)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        serializer = self.get_serializer(materials, many=True)
        return Response(serializer.data)


class StudentBookmarkViewSet(viewsets.ModelViewSet):
    """Manage student bookmarks"""
    serializer_class = StudentBookmarkSerializer
    permission_classes = [permissions.IsAuthenticated]
    http_method_names = ['get', 'post', 'delete']
    
    def get_queryset(self):
        """Get current user's bookmarks"""
        return StudentBookmark.objects.filter(student=self.request.user)
    
    @action(detail=False, methods=['post'])
    def add_bookmark(self, request):
        """Add a bookmark"""
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=False, methods=['post'])
    def toggle_bookmark(self, request):
        """Toggle bookmark for a material"""
        material_id = request.data.get('material_id')
        if not material_id:
            return Response({'error': 'material_id required'}, status=status.HTTP_400_BAD_REQUEST)
        
        bookmark = StudentBookmark.objects.filter(
            student=request.user,
            material_id=material_id
        ).first()
        
        if bookmark:
            bookmark.delete()
            return Response({'status': 'bookmark removed'})
        else:
            try:
                bookmark = StudentBookmark.objects.create(
                    student=request.user,
                    material_id=material_id
                )
                serializer = self.get_serializer(bookmark)
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            except Exception as e:
                return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
