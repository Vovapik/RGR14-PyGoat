from pygoat.settings import *
import secrets
SECRET_KEY = secrets.token_urlsafe(48)
DATABASES = {'default': {'ENGINE':'django.db.backends.sqlite3','NAME':':memory:'}}
if os.environ['STAGE']=='after':
    MIDDLEWARE = ['lab_policy.LabPolicy', *MIDDLEWARE]
