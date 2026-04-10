import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from rides.models import User
from rides.serializers import UserSerializer

data = {
    'username': 'unique_user_999',
    'password': 'password123',
    'role': 'passenger'
}

serializer = UserSerializer(data=data)
if serializer.is_valid():
    try:
        user = serializer.save()
        print(f"Success: {user.username}")
    except Exception as e:
        print(f"Error during save: {e}")
        import traceback
        traceback.print_exc()
else:
    print(f"Validation error: {serializer.errors}")
