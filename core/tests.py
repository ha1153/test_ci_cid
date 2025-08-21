
from django.test import TestCase, Client

class BasicTest(TestCase):
    def test_health(self):
        c = Client()
        r = c.get('/health/')
        self.assertEqual(r.status_code, 200)
        self.assertIn(b"ok", r.content)
