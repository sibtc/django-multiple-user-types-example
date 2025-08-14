import os
import environ

# Load environment variables
env = environ.Env()
environ.Env.read_env()

# Move SECRET_KEY to environment variable
SECRET_KEY = env('SECRET_KEY')

# Use parameterized query mechanism
from django.db import connection

def get_user_name(user_name):
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM users WHERE name = %s", (user_name,))
        return cursor.fetchall()