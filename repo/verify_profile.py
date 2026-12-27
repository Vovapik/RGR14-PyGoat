"""Check the defensive settings overlay offline, without booting the full site."""
import offline
import os, sys, secrets, hashlib, unittest
from pathlib import Path
from pygoat.snapshot import MIDDLEWARE
from importlib.metadata import version
if sys.argv[1:] != ['--original']:
    raise SystemExit('Expected --original with the exact PyGoat settings.py')
sys.argv.pop()
path = Path(__file__).parent / 'pygoat' / 'settings.py'
digest = hashlib.sha256(path.read_bytes()).hexdigest()
if digest != '306d06b5365fa15e78fe5e1071ce18eae35f374391b797033b3d4e89979e6bbb':
    raise SystemExit('Unexpected source revision')
os.environ.pop('DATABASE_URL', None)
key=secrets.token_urlsafe(48)
os.environ['LAB_DJANGO_KEY']=key
from pygoat import lab_settings as cfg
print('settings.py sha256',digest, 'Django',version('Django'),file=sys.stderr)
class Overlay(unittest.TestCase):
    def test_debug_off(self): self.assertFalse(cfg.DEBUG)
    def test_single_host(self): self.assertEqual(cfg.ALLOWED_HOSTS,['lab.test'])
    def test_no_extra_origins(self): self.assertEqual(cfg.CSRF_TRUSTED_ORIGINS,[])
    def test_secure_cookies(self): self.assertTrue(cfg.CSRF_COOKIE_SECURE and cfg.SESSION_COOKIE_SECURE)
    def test_host_only(self): self.assertEqual((cfg.SESSION_COOKIE_DOMAIN,cfg.CSRF_COOKIE_DOMAIN),(None,None))
    def test_key_source(self): self.assertTrue(cfg.SECRET_KEY == key)
    def test_first_layer(self): self.assertEqual(cfg.MIDDLEWARE[0],'pygoat.profile.LabPolicy')
    def test_existing_order(self): self.assertEqual(cfg.MIDDLEWARE[1:], MIDDLEWARE)
unittest.main(verbosity=2)
