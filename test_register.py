#!/usr/bin/env python
import os
import sys
import django
import json
import urllib.request

# Add the ai_backend directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'ai_backend'))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ai_backend.settings')
django.setup()

# Test register API
url = 'http://localhost:8000/api/auth/register/'
data = {
    'username': 'testuser123',
    'email': 'testuser123@example.com',
    'password': 'TestPassword123',
    'password2': 'TestPassword123',
    'role': 'student'
}
data_bytes = json.dumps(data).encode('utf-8')

try:
    req = urllib.request.Request(url, data=data_bytes, headers={'Content-Type': 'application/json'})
    with urllib.request.urlopen(req) as response:
        result = json.loads(response.read().decode('utf-8'))
        print(f"Status Code: {response.getcode()}")
        print(f"Response: {result}")
except urllib.error.HTTPError as e:
    error_data = json.loads(e.read().decode('utf-8'))
    print(f"Status Code: {e.code}")
    print(f"Error: {error_data}")
except Exception as e:
    print(f"Error: {e}")
