#!/usr/bin/env python
import os
import sys
import django

# Add the ai_backend directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'ai_backend'))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ai_backend.settings')
django.setup()

from django.contrib.auth import get_user_model

User = get_user_model()

# Check if user exists
try:
    user = User.objects.get(username='dimash')
    print(f"User 'dimash' found")
    print(f"Email: {user.email}")
    print(f"Password check (TestPass123): {user.check_password('TestPass123')}")
except User.DoesNotExist:
    print("User 'dimash' not found")
