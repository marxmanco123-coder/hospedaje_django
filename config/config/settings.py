from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent


SECRET_KEY = 'django-insecure-24rp1zkm%mxmc@9@hr=q$a6h3*+l)a)t^z8_qkl2tpa6kn5=&m'

DEBUG = True


ALLOWED_HOSTS = [
    "AngelMarx.pythonanywhere.com",
    "127.0.0.1",
    "localhost",
]


# Aplicaciones instaladas
INSTALLED_APPS = [

    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    'hospedaje',
]


# Middleware
MIDDLEWARE = [

    'django.middleware.security.SecurityMiddleware',

    'django.contrib.sessions.middleware.SessionMiddleware',

    'django.middleware.common.CommonMiddleware',

    'django.middleware.csrf.CsrfViewMiddleware',

    'django.contrib.auth.middleware.AuthenticationMiddleware',

    'django.contrib.messages.middleware.MessageMiddleware',

    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]


ROOT_URLCONF = 'config.urls'


# Configuración de plantillas
TEMPLATES = [

    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',

        'DIRS': [
            BASE_DIR / 'templates'
        ],

        'APP_DIRS': True,

        'OPTIONS': {

            'context_processors': [

                'django.template.context_processors.request',

                'django.contrib.auth.context_processors.auth',

                'django.contrib.messages.context_processors.messages',

            ],

        },

    },

]


WSGI_APPLICATION = 'config.wsgi.application'


# Base de datos SQLite
DATABASES = {

    'default': {

        'ENGINE': 'django.db.backends.sqlite3',

        'NAME': BASE_DIR / 'db.sqlite3',

    }

}



# Validación de contraseñas
AUTH_PASSWORD_VALIDATORS = [

    {
        'NAME':
        'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },

    {
        'NAME':
        'django.contrib.auth.password_validation.MinimumLengthValidator',
    },

    {
        'NAME':
        'django.contrib.auth.password_validation.CommonPasswordValidator',
    },

    {
        'NAME':
        'django.contrib.auth.password_validation.NumericPasswordValidator',
    },

]



# Idioma y zona horaria

LANGUAGE_CODE = 'es-pe'

TIME_ZONE = 'America/Lima'


USE_I18N = True

USE_TZ = True



# Archivos estáticos

STATIC_URL = 'static/'


STATICFILES_DIRS = [

    BASE_DIR / "static",

]

# Carpeta donde se recopilan los archivos estáticos cuando se ejecuta collectstatic
STATIC_ROOT = BASE_DIR / "staticfiles"


# ==========================
# CONFIGURACIÓN DE LOGIN
# ==========================

LOGIN_URL = '/login/'  # O el nombre de tu ruta de login

LOGIN_REDIRECT_URL = "/inicio/"  # Página de inicio después del login

LOGOUT_REDIRECT_URL = "/login/"


# ==========================
# CONFIGURACIÓN DE CORREO
# ==========================

EMAIL_BACKEND = "django.core.mail.backends.smtp.EmailBackend"

EMAIL_HOST = "smtp.gmail.com"

EMAIL_PORT = 587

EMAIL_USE_TLS = True

EMAIL_HOST_USER = "your-email@gmail.com"

EMAIL_HOST_PASSWORD = "your-email-password"

DEFAULT_FROM_EMAIL = "Hospedaje <your-email@gmail.com>"



DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'