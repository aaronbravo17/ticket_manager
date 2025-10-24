
from base.settings.base import *

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

ALLOWED_HOSTS = ['*']
CORS_ALLOWED_ORIGINS = [
    "http://localhost:4200",
    "http://localhost:5173",
]

# Database
# https://docs.djangoproject.com/en/5.0/ref/settings/#databases

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql_psycopg2',
        'NAME': get_secret('LOCAL_DATABASE_NAME'),
        'USER': get_secret('LOCAL_DATABASE_USER'),
        'PASSWORD': get_secret('LOCAL_DATABASE_PASSWORD'),
        'HOST': get_secret('LOCAL_DATABASE_HOST'),
        'PORT': get_secret('LOCAL_DATABASE_PORT'),
    }
}

# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/5.0/howto/static-files/

STATIC_URL = 'static/'
# STATICFILES_DIRS = [BASE_DIR / 'static']

MEDIA_URL = 'media/'
MEDIA_ROOT = BASE_DIR / 'media'

# email settings
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'