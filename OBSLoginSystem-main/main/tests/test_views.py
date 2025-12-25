from django.test import TestCase, SimpleTestCase

class ViewTests(SimpleTestCase):
    def test_home_status_code(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
    
    def test_forgotpass_status_code(self):
        response = self.client.get('/forgotpassword')
        self.assertEqual(response.status_code, 200)

    def test_emailverify_status_code(self):
        response = self.client.get('/verifyemail')
        self.assertEqual(response.status_code, 200)

    def test_phoneverify_status_code(self):
        response = self.client.get('/verifyphone')
        self.assertEqual(response.status_code, 200)
    
    def test_forgotpass_email_status_code(self):
        response = self.client.get('/forgotpassword/email')
        self.assertEqual(response.status_code, 200)
    
    def test_forgotpass_email_status_code(self):
        response = self.client.get('/forgotpassword/phone')
        self.assertEqual(response.status_code, 200)

    def test_resetpassword_status_code(self):
        response = self.client.get('/resetpassword')
        self.assertEqual(response.status_code, 200)