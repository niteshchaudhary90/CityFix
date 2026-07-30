from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = 'django-insecure-cityfix-secret-key-2024'
DEBUG = True
ALLOWED_HOSTS = ['127.0.0.1', 'localhost']
# Custom error pages
handler404 = 'issues.views.custom_404'

INSTALLED_APPS = [
    'jazzmin',              # ← ADD THIS FIRST!

    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # Our Apps
    'issues',
    'users',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'cityfix.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
    'django.template.context_processors.debug',
    'django.template.context_processors.request',
    'django.contrib.auth.context_processors.auth',
    'django.contrib.messages.context_processors.messages',
    'issues.context_processors.notifications_count',  # ← ADD THIS!
],
        },
    },
]

WSGI_APPLICATION = 'cityfix.wsgi.application'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'Asia/Kathmandu'
USE_I18N = True
USE_TZ = True

STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'static']

MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

LOGIN_URL = '/users/login/'
LOGIN_REDIRECT_URL = '/'
LOGOUT_REDIRECT_URL = '/users/login/'

# ── Email Settings (Real Gmail) ──
import os

if os.environ.get('PRODUCTION'):
    EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
    EMAIL_HOST = 'smtp.gmail.com'
    EMAIL_PORT = 587
    EMAIL_USE_TLS = True
    EMAIL_USE_SSL = False
    EMAIL_HOST_USER = 'niteshchy892@gmail.com'
    EMAIL_HOST_PASSWORD = 'qlfseihjacpxvnpi'
    DEFAULT_FROM_EMAIL = 'CityFix <niteshchy892@gmail.com>'
    EMAIL_TIMEOUT = 30
else:
    EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
    EMAIL_HOST = 'smtp.gmail.com'
    EMAIL_PORT = 587
    EMAIL_USE_TLS = True
    EMAIL_USE_SSL = False
    EMAIL_HOST_USER = 'niteshchy892@gmail.com'
    EMAIL_HOST_PASSWORD = 'qlfseihjacpxvnpi'
    DEFAULT_FROM_EMAIL = 'CityFix <niteshchy892@gmail.com>'
    EMAIL_TIMEOUT = 30
    
    # ── Jazzmin Admin Settings ──
JAZZMIN_SETTINGS = {
    "site_title": "CityFix Admin",
    "site_header": "CityFix Administration",
    "site_brand": "🏙️ CityFix",
    "welcome_sign": "Welcome to CityFix Admin Panel!",
    "copyright": "CityFix Community Issue Reporter © 2026",
    "search_model": ["auth.User", "issues.Issue"],

    # ── Top Menu ──
    "topmenu_links": [
        {"name": "🏠 Home", "url": "/", "new_window": False},
        {"name": "🗺️ Map", "url": "/map/", "new_window": False},
        {"name": "📋 Issues", "url": "/dashboard/", "new_window": False},
    ],

    # ── User Menu ──
    "usermenu_links": [
        {"name": "🏠 View Site", "url": "/", "new_window": False},
    ],

    "show_sidebar": True,
    "navigation_expanded": True,

    # ── Icons ──
    "icons": {
        "auth": "fas fa-users-cog",
        "auth.user": "fas fa-user-shield",
        "auth.Group": "fas fa-users",
        "issues.Issue": "fas fa-exclamation-triangle",
        "issues.Category": "fas fa-tags",
        "issues.StatusUpdate": "fas fa-history",
        "issues.Notification": "fas fa-bell",
    },

    "default_icon_parents": "fas fa-folder",
    "default_icon_children": "fas fa-file",

    # ── Hide Recent Actions icons ──
    "related_modal_active": True,
    "custom_css": "admin_custom.css",
    "custom_js": None,
    "use_google_fonts_cdn": True,
    "show_ui_builder": False,

    # ── Change "Users" to "Admin Accounts" ──
    "changeform_format": "horizontal_tabs",
}

JAZZMIN_UI_TWEAKS = {
    "navbar_small_text": False,
    "footer_small_text": False,
    "body_small_text": False,
    "brand_small_text": False,
    "brand_colour": "navbar-primary",
    "accent": "accent-primary",
    "navbar": "navbar-dark",
    "no_navbar_border": False,
    "navbar_fixed": True,
    "layout_boxed": False,
    "footer_fixed": False,
    "sidebar_fixed": True,
    "sidebar": "sidebar-dark-primary",
    "sidebar_nav_small_text": False,
    "sidebar_disable_expand": False,
    "sidebar_nav_child_indent": True,
    "sidebar_nav_compact_style": False,
    "sidebar_nav_legacy_style": False,
    "sidebar_nav_flat_style": False,
    "theme": "default",
    "dark_mode_theme": None,
    "button_classes": {
        "primary": "btn-primary",
        "secondary": "btn-secondary",
        "info": "btn-info",
        "warning": "btn-warning",
        "danger": "btn-danger",
        "success": "btn-success",
    },
}
STATIC_ROOT = BASE_DIR / 'staticfiles'
