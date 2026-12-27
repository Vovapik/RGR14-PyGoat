import os,unittest,logging
os.environ['DJANGO_SETTINGS_MODULE']='lab_settings'
import django
django.setup()
logging.disable(logging.CRITICAL)
from django.core.management import call_command
from django.test import Client, RequestFactory
from django.http import HttpResponse
from lab_policy import LabPolicy
assert os.environ['STAGE']=='after'
assert os.listdir('/sys/class/net')==['lo'] and not open('/proc/net/route').read().splitlines()[1:]
call_command('migrate',interactive=False,verbosity=0)

class Extra(unittest.TestCase):
    def test_login_policy(self):
        c=Client(HTTP_HOST='localhost',enforce_csrf_checks=True)
        r=c.get('/login/',secure=True)
        self.assertEqual(r.status_code,200)
        self.assertIn("form-action 'self'",r['Content-Security-Policy'])
        self.assertIn('private',r['Cache-Control'])
        self.assertIn('no-store',r['Cache-Control'])
        self.assertEqual(c.post('/login/',{},secure=True,HTTP_REFERER='https://localhost/login/',HTTP_X_CSRFTOKEN=c.cookies['csrftoken'].value).status_code,403)

    def test_existing_csp(self):
        key='Content-Security-Policy'
        request=RequestFactory().get('/register',secure=True,HTTP_HOST='localhost')
        response=LabPolicy(lambda r: HttpResponse(headers={key:"base-uri 'none'"}))(request)
        self.assertEqual(response[key],"base-uri 'none', form-action 'self'")

    def test_unrelated_response(self):
        request=RequestFactory().get('/',secure=True,HTTP_HOST='localhost')
        response=LabPolicy(lambda r: HttpResponse())(request)
        self.assertNotIn('Content-Security-Policy',response)
        self.assertNotIn('Cache-Control',response)

unittest.main(verbosity=2)
