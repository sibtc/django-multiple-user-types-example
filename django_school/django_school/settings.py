import os
import environ

# Load environment variables
env = environ.Env()

# Load SECRET_KEY from environment variable
SECRET_KEY = env('SECRET_KEY')

# Load database settings from environment variables
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': os.path.join(BASE_DIR, 'db.sqlite3'),
    }
}

# Load other settings from environment variables
LANGUAGE_CODE = env('LANGUAGE_CODE')
TIME_ZONE = env('TIME_ZONE')
USE_I18N = env('USE_I18N')
USE_L10N = env('USE_L10N')
USE_TZ = env('USE_TZ')

# Load static files settings from environment variables
STATIC_URL = env('STATIC_URL')
STATICFILES_DIRS = [os.path.join(BASE_DIR, 'static')]

# Load custom Django auth settings from environment variables
AUTH_USER_MODEL = env('AUTH_USER_MODEL')
LOGIN_URL = env('LOGIN_URL')
LOGOUT_URL = env('LOGOUT_URL')
LOGIN_REDIRECT_URL = env('LOGIN_REDIRECT_URL')
LOGOUT_REDIRECT_URL = env('LOGOUT_REDIRECT_URL')

# Load messages built-in framework settings from environment variables
MESSAGE_TAGS = {
    messages.DEBUG: env('MESSAGE_TAGS_DEBUG'),
    messages.INFO: env('MESSAGE_TAGS_INFO'),
    messages.SUCCESS: env('MESSAGE_TAGS_SUCCESS'),
    messages.WARNING: env('MESSAGE_TAGS_WARNING'),
    messages.ERROR: env('MESSAGE_TAGS_ERROR'),
}

# Load third-party apps configuration from environment variables
CRISPY_TEMPLATE_PACK = env('CRISPY_TEMPLATE_PACK')