import os,sys,unittest,logging
os.environ['DJANGO_SETTINGS_MODULE']='lab_settings'
import django
django.setup()
logging.disable(logging.CRITICAL)
from django.test import Client
from django.core.management import call_command
from django.urls import resolve
from django.conf import settings
assert os.listdir('/sys/class/net')==['lo']
assert not open('/proc/net/route').read().splitlines()[1:]
print('network=lo routes=0 Django',django.get_version(),'Python',sys.version.split()[0])
call_command('migrate',interactive=False,verbosity=0)
print('SQLite migrations OK',len(settings.MIDDLEWARE),'middleware')
for path in ['/register','/login/']:
 print(path,resolve(path).view_name)
class Forms(unittest.TestCase):
 def setUp(self):
    self.c=Client(enforce_csrf_checks=True,HTTP_HOST='localhost')
    self.r=self.c.get('/register',secure=True)
    self.assertEqual(self.r.status_code,200)
 def post(self,origin=True,token=True):
    kw={'HTTP_REFERER':'https://localhost/register'}
    if origin: kw['HTTP_ORIGIN']='https://localhost'
    if token: kw['HTTP_X_CSRFTOKEN']=self.c.cookies['csrftoken'].value
    return self.c.post('/register',{},secure=True,**kw)
 def test_01_host(self):
    self.assertEqual(self.c.get('/register',secure=True,HTTP_HOST='127.0.0.1').status_code,403)
 def test_02_origin(self):
    self.assertEqual(self.post(False).status_code,403)
 def test_03_cache(self):
    self.assertIn('no-store',self.r.get('Cache-Control',''))
 def test_04_referrer(self):
    self.assertEqual(self.r.get('Referrer-Policy'),'same-origin')
 def test_05_forms(self):
    self.assertIn("form-action 'self'",self.r.get('Content-Security-Policy',''))
 def test_06_form(self):
    self.assertIn(b'<form',self.r.content)
 def test_07_validation(self):
    self.assertEqual(self.post().status_code,200)
 def test_08_csrf(self):
    self.assertEqual(self.post(token=False).status_code,403)
 def test_09_login(self):
    r=self.c.get('/login/',secure=True)
    self.assertEqual(r.status_code,200)
    self.assertIn('no-store',r.get('Cache-Control',''))
    self.assertEqual(r.get('Referrer-Policy'),'same-origin')
 def test_10_home(self):
    self.assertEqual(self.c.get('/',secure=True).status_code,302)
unittest.main(verbosity=2)
