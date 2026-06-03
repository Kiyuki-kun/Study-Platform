#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ai_backend.settings')
django.setup()

from django.contrib.auth import get_user_model
from materials.models import StudyMaterial, Subject
from quizzes.models import Quiz, Question, QuestionOption

User = get_user_model()

# Create admin
admin, created = User.objects.get_or_create(
    username='admin',
    defaults={'email': 'admin@example.com', 'role': 'teacher'}
)
if created:
    admin.set_password('admin123')
    admin.save()
    print('✓ Created admin user')

# Create subjects
subjects = {}
for name in ['Mathematics', 'Physics', 'Chemistry', 'Biology', 'English']:
    s, _ = Subject.objects.get_or_create(name=name)
    subjects[name] = s

# Create materials
materials_data = [
    ('Algebra Basics', 'Learn algebraic operations', 'beginner', 'Mathematics'),
    ('Quadratic Equations', 'Master equation solving', 'intermediate', 'Mathematics'),
    ('Newton Laws', 'Understand motion laws', 'intermediate', 'Physics'),
    ('Atomic Structure', 'Explore atoms', 'beginner', 'Chemistry'),
    ('Cell Biology', 'Cell structures and functions', 'beginner', 'Biology'),
]

materials_count = 0
for title, desc, diff, subj in materials_data:
    material, created = StudyMaterial.objects.get_or_create(
        title=title,
        defaults={
            'description': desc,
            'content': desc,
            'author': admin,
            'subject': subjects[subj],
            'difficulty': diff,
            'is_published': True
        }
    )
    if created:
        materials_count += 1

print(f'✓ {materials_count} new materials created')

# Create quizzes
quizzes_data = [
    ('Algebra Quiz', 'Test algebra', 'Mathematics', 30),
    ('Physics Quiz', 'Test physics', 'Physics', 45),
]

quizzes_count = 0
for title, desc, subj, dur in quizzes_data:
    quiz, created = Quiz.objects.get_or_create(
        title=title,
        defaults={
            'description': desc,
            'author': admin,
            'subject': subj,
            'duration_minutes': dur,
            'is_published': True
        }
    )
    if created:
        quizzes_count += 1
        # Add questions
        for i in range(2):
            q, _ = Question.objects.get_or_create(
                quiz=quiz,
                order=i+1,
                defaults={
                    'question_text': f'Question {i+1}',
                    'question_type': 'multiple_choice',
                    'points': 10
                }
            )
            for j, opt in enumerate(['Option A', 'Option B', 'Option C']):
                QuestionOption.objects.get_or_create(
                    question=q,
                    order=j+1,
                    defaults={
                        'text': opt,
                        'is_correct': j == 0
                    }
                )

print(f'✓ {quizzes_count} new quizzes created')
print('✅ Database seeding completed!')
