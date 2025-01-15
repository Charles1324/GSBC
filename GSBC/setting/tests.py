from django.test import TestCase
from .factories import *
from django.urls import reverse

# Create your tests here.
class TestSettingViews(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.superuser = UserFactory.create(is_superuser=True)
        cls.lambda_user = UserFactory.create()
    

    def test_view_show_setting(self):
        url = reverse('show_setting')

        # Test without login
        response = self.client.get(url)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, "/")

        # Test with login but not superuser
        self.client.login(username=self.lambda_user.username, password='1234')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, "/")

        # Test with login and superuser
        self.client.login(username=self.superuser.username, password='1234')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)


    def test_view_support_setting(self):
        url = reverse('supports_settings')

        # Test without login
        response = self.client.get(url)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, "/")
        
        # Test with login but not superuser
        self.client.login(username=self.lambda_user.username, password='1234')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, "/")

        # Test with login and superuser
        self.client.login(username=self.superuser.username, password='1234')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)


    def test_view_edit_support(self):
        url = reverse('edit_support')

        # Test without login
        response = self.client.get(url, {"customer" : self.purchase_order.customer, "state" : ""})
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, "/")
        
        # Test with login but not superuser
        self.client.login(username=self.lambda_user.username, password='1234')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, "/")

        # Test with login and superuser
        self.client.login(username=self.superuser.username, password='1234')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)