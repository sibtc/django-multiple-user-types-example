import os
import environ

env = environ.Env()

# Build paths inside the project like this: os.path.join(BASE_DIR, ...)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Load secret key from environment variable or secrets management service
SECRET_KEY = env('SECRET_KEY')

# ... (rest of the settings remain the same)