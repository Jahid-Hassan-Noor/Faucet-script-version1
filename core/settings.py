from pathlib import Path
import os

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = os.getenv('DJANGO_SECRET_KEY', 'django-insecure-local-development-only')

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True
# DEBUG = False

ALLOWED_HOSTS = ['*']
# ALLOWED_HOSTS = ['127.0.0.1', 'localhost']


# Application definition

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'django.contrib.sites',
    'django_cleanup.apps.CleanupConfig',
]

SITE_ID = 2
# SITE_ID = 3
# SITE_ID = 1

EXTERNAL_APPS = [
    'tinymce',
    'django_recaptcha',
    'captcha',
    'home',
    'user_app',
    'manager_app',
    'notifications',
    'django_extensions',

]

INSTALLED_APPS += EXTERNAL_APPS


MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
    'core.middlewares.vpn_proxy_middleware.vpn_proxy_checker',
]

ROOT_URLCONF = 'core.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR, "templates"],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                'home.context_processors.website_details',
            ],
        },
    },
]

WSGI_APPLICATION = 'core.wsgi.application'
# ASGI_APPLICATION = "core.asgi.application"


# Database
# https://docs.djangoproject.com/en/4.1/ref/settings/#databases

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': os.path.join(BASE_DIR, 'db.sqlite3'),
    }
}


# Password validation
# https://docs.djangoproject.com/en/4.1/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# Internationalization
# https://docs.djangoproject.com/en/4.1/topics/i18n/

LANGUAGE_CODE = 'en-us'

TIME_ZONE = 'UTC'

USE_I18N = True

USE_TZ = False


# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/4.1/howto/static-files/

STATIC_URL = '/static/'
MEDIA_URL = '/media/'
STATICFILES_DIRS = [os.path.join(BASE_DIR, 'static'),]
MEDIAFILES_DIRS = [os.path.join(BASE_DIR, 'media'),]
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')
# MEDIA_ROOT = BASE_DIR / "media"
# STATIC_ROOT = "/var/www/soul/static/"
# MEDIA_ROOT = "/var/www/soul/media/"

# Default primary key field type
# https://docs.djangoproject.com/en/4.1/ref/settings/#default-auto-field

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'


# SMTP Gmail
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_USE_TLS = True
EMAIL_PORT = 587
EMAIL_HOST_USER = os.getenv('EMAIL_HOST_USER', '')
EMAIL_HOST_PASSWORD = os.getenv('EMAIL_HOST_PASSWORD', '')


# Google Rcaptcha 
# Local Server
RECAPTCHA_PUBLIC_KEY = os.getenv('RECAPTCHA_PUBLIC_KEY', '')
RECAPTCHA_PRIVATE_KEY = os.getenv('RECAPTCHA_PRIVATE_KEY', '')

# litebits.online Domain
# RECAPTCHA_PUBLIC_KEY = '6LdNntEpAAAAALZKwEPLAUrVkcLgNNPvQYuHEJsw'
# RECAPTCHA_PRIVATE_KEY = '6LdNntEpAAAAAF4uSk0TyB3TMfZmaUevLr1-xEZq'

# claimcrypto.cc Domain
# RECAPTCHA_PUBLIC_KEY = '6LcSGjMqAAAAAPlB29L2pa23iXNULquwvQKJhRll'
# RECAPTCHA_PRIVATE_KEY = '6LcSGjMqAAAAAOfaPnOz4LsZBFNbxGmMdXV7ivA_'



# coindoog.com Domain
# RECAPTCHA_PUBLIC_KEY = '6LexziArAAAAAFuW-2mJjwwBMug_-fK24rAWHtQt'
# RECAPTCHA_PRIVATE_KEY = '6LexziArAAAAADMENkU1w6LiIqGrBgGKmXbgejaz'












# sudo nano /etc/systemd/system/coindoog.com.gunicorn.socket

# [Unit]
# Description=coindoog.com.gunicorn socket

# [Socket]
# ListenStream=/run/coindoog.com.gunicorn.sock

# [Install]
# WantedBy=sockets.target

# sudo nano /etc/systemd/system/coindoog.com.gunicorn.service


# [Unit]
# Description=coindoog.com.gunicorn daemon
# Requires=coindoog.com.gunicorn.socket
# After=network.target

# [Service]
# User=noor
# Group=sudo
# WorkingDirectory=/home/noor/soul
# ExecStart=/home/noor/soul/env/bin/gunicorn \
#           --access-logfile - \
#           --workers 3 \
#           --bind unix:/run/coindoog.com.gunicorn.sock \
#           core.wsgi:application

# [Install]
# WantedBy=multi-user.target


# systemctl start coindoog.com.gunicorn.socket
# systemctl start coindoog.com.gunicorn.service

# systemctl enable coindoog.com.gunicorn.socket
# systemctl enable coindoog.com.gunicorn.service

# systemctl status coindoog.com.gunicorn.socket
# systemctl status coindoog.com.gunicorn.service

# systemctl daemon-reload
# systemctl restart coindoog.com.gunicorn
# service nginx restart


# nano /etc/nginx/sites-available/coindoog.com

# server{
#     listen 80;
#     listen [::]:80;

#     server_name coindoog.com www.coindoog.com;

#     location = /favicon.ico { access_log off; log_not_found off; }

#     location / {
#         proxy_set_header Host $http_host;
#         proxy_set_header X-Real-IP $remote_addr;
#         proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
#         proxy_set_header X-Forwarded-Proto $scheme;
#         proxy_pass http://unix:/run/coindoog.com.gunicorn.sock;
#     }

#     location  /static/ {
#         root /var/www/soul;
#     }

#     location  /media/ {
#         root /var/www/soul;
#     }
# }

# ln -s /etc/nginx/sites-available/coindoog.com /etc/nginx/sites-enabled/coindoog.com


# certbot --nginx -d coindoog.com -d www.coindoog.com

# scp settings.py noor@djangonoor.vps.webdock.cloud:~/soul/core