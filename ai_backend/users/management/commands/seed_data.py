from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from materials.models import StudyMaterial, Subject, Tag
from quizzes.models import Quiz, Question, QuestionOption
from progress.models import StudentProgress

User = get_user_model()

class Command(BaseCommand):
    help = 'Seed the database with sample data'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Starting database seeding...'))
        
        # Create admin user for testing
        admin, _ = User.objects.get_or_create(
            username='admin',
            defaults={
                'email': 'admin@example.com',
                'role': 'teacher',
                'is_staff': True,
                'is_superuser': True
            }
        )
        if _:
            admin.set_password('admin123')
            admin.save()
            self.stdout.write(self.style.SUCCESS('✓ Created admin user'))
        
        # Create subjects
        subjects_data = [
            {'name': 'Mathematics', 'description': 'Learn mathematics fundamentals'},
            {'name': 'Physics', 'description': 'Understand physics concepts'},
            {'name': 'Chemistry', 'description': 'Explore chemistry principles'},
            {'name': 'Biology', 'description': 'Study living organisms'},
            {'name': 'English', 'description': 'Improve language skills'},
        ]
        subjects = {}
        for data in subjects_data:
            subject, _ = Subject.objects.get_or_create(name=data['name'], defaults=data)
            subjects[data['name']] = subject
        self.stdout.write(self.style.SUCCESS(f'✓ Created {len(subjects)} subjects'))
        
        # Create tags
        tags_data = ['Important', 'Review', 'Difficult', 'Easy', 'Final Exam']
        tags = {}
        for tag_name in tags_data:
            tag, _ = Tag.objects.get_or_create(name=tag_name)
            tags[tag_name] = tag
        self.stdout.write(self.style.SUCCESS(f'✓ Created {len(tags)} tags'))
        
        # Create study materials
        materials_data = [
            {
                'title': 'Algebra Basics',
                'description': 'Learn fundamental algebraic operations and expressions',
                'content': 'Algebra is a branch of mathematics dealing with symbols and the rules for manipulating them...',
                'subject': 'Mathematics',
                'difficulty': 'beginner',
                'tags': ['Important', 'Easy'],
            },
            {
                'title': 'Quadratic Equations',
                'description': 'Master solving quadratic equations using various methods',
                'content': 'A quadratic equation is a polynomial equation of the second degree...',
                'subject': 'Mathematics',
                'difficulty': 'intermediate',
                'tags': ['Review', 'Important'],
            },
            {
                'title': 'Newton\'s Laws of Motion',
                'description': 'Understand the three fundamental laws of motion',
                'content': 'Newton\'s three laws form the foundation of classical mechanics...',
                'subject': 'Physics',
                'difficulty': 'intermediate',
                'tags': ['Important', 'Difficult'],
            },
            {
                'title': 'Atomic Structure',
                'description': 'Explore the structure of atoms and subatomic particles',
                'content': 'An atom is the smallest unit of an element that retains its chemical properties...',
                'subject': 'Chemistry',
                'difficulty': 'beginner',
                'tags': ['Easy', 'Important'],
            },
            {
                'title': 'Cell Biology Fundamentals',
                'description': 'Introduction to cell structure and functions',
                'content': 'The cell is the basic unit of life. All living organisms are composed of cells...',
                'subject': 'Biology',
                'difficulty': 'beginner',
                'tags': ['Easy', 'Important'],
            },
            {
                'title': 'Shakespeare\'s Sonnets',
                'description': 'Analyze and understand Shakespeare\'s poetry',
                'content': 'Shakespeare\'s sonnets are a collection of 154 poems written in Early Modern English...',
                'subject': 'English',
                'difficulty': 'intermediate',
                'tags': ['Review'],
            },
        ]
        
        materials = []
        for data in materials_data:
            material, created = StudyMaterial.objects.get_or_create(
                title=data['title'],
                defaults={
                    'description': data['description'],
                    'content': data['content'],
                    'author': admin,
                    'subject': subjects[data['subject']],
                    'difficulty': data['difficulty'],
                    'is_published': True,
                    'views_count': 0,
                }
            )
            if created:
                for tag_name in data['tags']:
                    material.tags.add(tags[tag_name])
                material.save()
                materials.append(material)
        
        self.stdout.write(self.style.SUCCESS(f'✓ Created {len(materials)} study materials'))
        
        # Create quizzes
        quizzes_data = [
            {
                'title': 'Algebra Quiz',
                'description': 'Test your algebra knowledge',
                'subject': 'Mathematics',
                'max_attempts': 3,
                'passing_score': 70,
                'duration_minutes': 30,
            },
            {
                'title': 'Physics Fundamentals',
                'description': 'Basic physics concepts quiz',
                'subject': 'Physics',
                'max_attempts': 2,
                'passing_score': 60,
                'duration_minutes': 45,
            },
            {
                'title': 'Chemistry Basics',
                'description': 'Introduction to chemistry',
                'subject': 'Chemistry',
                'max_attempts': 3,
                'passing_score': 65,
                'duration_minutes': 40,
            },
        ]
        
        quizzes = []
        questions_data = [
            {
                'quiz_index': 0,
                'questions': [
                    {
                        'text': 'What is 2 + 2?',
                        'type': 'multiple_choice',
                        'points': 10,
                        'options': [
                            {'text': '3', 'is_correct': False},
                            {'text': '4', 'is_correct': True},
                            {'text': '5', 'is_correct': False},
                            {'text': '6', 'is_correct': False},
                        ]
                    },
                    {
                        'text': 'Solve: x + 5 = 12. What is x?',
                        'type': 'multiple_choice',
                        'points': 15,
                        'options': [
                            {'text': '5', 'is_correct': False},
                            {'text': '6', 'is_correct': False},
                            {'text': '7', 'is_correct': True},
                            {'text': '8', 'is_correct': False},
                        ]
                    },
                ]
            },
            {
                'quiz_index': 1,
                'questions': [
                    {
                        'text': 'Newton\'s First Law states that an object in motion stays in motion unless acted upon by an external force. (True/False)',
                        'type': 'true_false',
                        'points': 10,
                        'options': [
                            {'text': 'True', 'is_correct': True},
                            {'text': 'False', 'is_correct': False},
                        ]
                    },
                    {
                        'text': 'What is the SI unit of force?',
                        'type': 'multiple_choice',
                        'points': 20,
                        'options': [
                            {'text': 'Watt', 'is_correct': False},
                            {'text': 'Newton', 'is_correct': True},
                            {'text': 'Joule', 'is_correct': False},
                            {'text': 'Meter', 'is_correct': False},
                        ]
                    },
                ]
            },
        ]
        
        for data in quizzes_data:
            quiz, created = Quiz.objects.get_or_create(
                title=data['title'],
                defaults={
                    'description': data['description'],
                    'author': admin,
                    'subject': data['subject'],
                    'max_attempts': data['max_attempts'],
                    'passing_score': data['passing_score'],
                    'duration_minutes': data['duration_minutes'],
                    'is_published': True,
                }
            )
            if created:
                quizzes.append(quiz)
        
        self.stdout.write(self.style.SUCCESS(f'✓ Created {len(quizzes)} quizzes'))
        
        # Add questions to quizzes
        for quiz_data in questions_data:
            if quiz_data['quiz_index'] < len(quizzes):
                quiz = quizzes[quiz_data['quiz_index']]
            else:
                # If quiz already existed, fetch it
                quiz = Quiz.objects.filter(is_published=True)[quiz_data['quiz_index']]
            for idx, q_data in enumerate(quiz_data['questions'], 1):
                question, q_created = Question.objects.get_or_create(
                    quiz=quiz,
                    order=idx,
                    defaults={
                        'question_text': q_data['text'],
                        'question_type': q_data['type'],
                        'points': q_data['points'],
                    }
                )
                if q_created:
                    for opt_idx, opt_data in enumerate(q_data['options'], 1):
                        QuestionOption.objects.get_or_create(
                            question=question,
                            order=opt_idx,
                            defaults={
                                'text': opt_data['text'],
                                'is_correct': opt_data['is_correct']
                            }
                        )
        
        self.stdout.write(self.style.SUCCESS('✓ Created quiz questions and options'))
        
        # Create student user for progress tracking
        student, _ = User.objects.get_or_create(
            username='testuser456',
            defaults={
                'email': 'test456@example.com',
                'role': 'student',
            }
        )
        
        # Create student progress
        progress, _ = StudentProgress.objects.get_or_create(
            student=student,
            defaults={
                'total_study_hours': 25,
                'materials_viewed': 6,
                'quizzes_completed': 2,
                'current_streak': 7,
                'longest_streak': 14,
            }
        )
        
        self.stdout.write(self.style.SUCCESS('✓ Created student progress data'))
        
        self.stdout.write(self.style.SUCCESS('\n✅ Database seeding completed successfully!'))
        self.stdout.write(self.style.WARNING('\nTest Accounts:'))
        self.stdout.write(self.style.WARNING('Admin: admin / admin123'))
        self.stdout.write(self.style.WARNING('Student: testuser456 / TestPass123'))
