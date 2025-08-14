import os
import environ

env = environ.Env()

SECRET_KEY = env('SECRET_KEY')

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': os.path.join(BASE_DIR, 'db.sqlite3'),
    }
}

# Use parameterized queries instead of string formatting
from django.db import connection

def get_user_data(name):
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM users WHERE name = %s", [name])
        return cursor.fetchall()