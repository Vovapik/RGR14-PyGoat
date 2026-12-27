import offline
import os, sys, secrets, unittest
from django.conf import settings
from django.http import JsonResponse
from django.middleware.csrf import get_token
from django.test import Client
from django.urls import path
import django

mode = sys.argv.pop(1)
if mode not in ('before','after'):
    raise ValueError(mode)
if os.getenv('PG_SOURCE'):
    from pygoat.settings import MIDDLEWARE
    from pygoat.snapshot import MIDDLEWARE as recorded
    if MIDDLEWARE != recorded: raise ValueError('middleware drift')
    print('original settings verified',file=sys.stderr)
else:
    from pygoat.snapshot import MIDDLEWARE
mw=[name for name in MIDDLEWARE if name.startswith(('django.middleware.security.',
    'django.middleware.common.', 'django.middleware.csrf.', 'django.middleware.clickjacking.'))]
if len(mw)!=4: raise ValueError('unexpected component count')
if mode=='after': mw.insert(0,'pygoat.profile.LabPolicy')
settings.configure(SECRET_KEY=secrets.token_urlsafe(48),ROOT_URLCONF=__name__,
    ALLOWED_HOSTS=['lab.test','alias.test'],MIDDLEWARE=mw,
    SECURE_REFERRER_POLICY='origin',DEBUG=False)
from pygoat.wsgi import application
print(django.get_version(),mode,mw,file=sys.stderr)
def sample(request):
    return JsonResponse({'ok':True,'csrf':get_token(request)})
urlpatterns=[path('fixture/',sample)]

class Policy(unittest.TestCase):
    def setUp(self):
        self.c=Client(enforce_csrf_checks=True,HTTP_HOST='lab.test')
        self.r=self.c.get('/fixture/',secure=True)
    def post(self,**kwargs):
        return self.c.post('/fixture/',secure=True,**kwargs)
    def test_01_host(self):
        self.assertEqual(self.c.get('/fixture/',secure=True,HTTP_HOST='alias.test').status_code,403)
    def test_02_origin(self):
        self.assertEqual(self.post(HTTP_REFERER='https://lab.test/',HTTP_X_CSRFTOKEN=self.r.json()['csrf']).status_code,403)
    def test_03_cache(self):
        self.assertIn('no-store',self.r.get('Cache-Control',''))
    def test_04_referrer(self):
        self.assertEqual(self.r.get('Referrer-Policy'),'same-origin')
    def test_05_forms(self):
        self.assertIn("form-action 'self'",self.r.get('Content-Security-Policy',''))
    def test_06_read(self):
        self.assertTrue(self.r.json()['ok'])
    def test_07_post(self):
        self.assertEqual(self.post(HTTP_ORIGIN='https://lab.test',HTTP_X_CSRFTOKEN=self.r.json()['csrf']).status_code,200)
    def test_08_csrf(self):
        self.assertEqual(self.post(HTTP_ORIGIN='https://lab.test').status_code,403)
    def test_09_frame(self):
        self.assertEqual(self.r.get('X-Frame-Options'),'DENY')
    def test_10_egress(self):
        import socket
        with self.assertRaises(PermissionError): socket.socket()
unittest.main(verbosity=2)
