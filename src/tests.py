import unittest
from app import app

class TestCalculator(unittest.TestCase):
    
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True
    
    def test_hello(self):
        response = self.app.get('/')
        self.assertEqual(response.data, b'Hello World!')
    
    def test_add(self):
        response = self.app.get('/add?a=5&b=3')
        self.assertIn(b'8.0', response.data)
    
    def test_sub(self):
        response = self.app.get('/sub?a=10&b=4')
        self.assertIn(b'6.0', response.data)
    
    def test_mul(self):
        response = self.app.get('/mul?a=3&b=4')
        self.assertIn(b'12.0', response.data)
    
    def test_div(self):
        response = self.app.get('/div?a=10&b=2')
        self.assertIn(b'5.0', response.data)

if __name__ == '__main__':
    unittest.main()