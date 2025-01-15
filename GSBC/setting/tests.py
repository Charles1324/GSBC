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


class TestSupportViews(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.superuser = UserFactory.create(is_superuser=True)
        cls.lambda_user = UserFactory.create()

        cls.support = SupportFactory.create()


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
        url = reverse('edit_support', kwargs={"support_id" : self.support.support_id})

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


    def test_view_update_support(self):
        support_info_for_update = {"id": self.support.support_id, "name": "Updated Support", "size": 54, "price_one": 15, "price_two": 25, "price_three": 35}
        url = reverse('update_support')

        # Test without login
        response = self.client.get(url, support_info_for_update)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, "/")
        
        # Test with login but not superuser
        self.client.login(username=self.lambda_user.username, password='1234')
        response = self.client.get(url, support_info_for_update)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, "/")

        # Test with login and superuser
        self.client.login(username=self.superuser.username, password='1234')
        response = self.client.post(url, support_info_for_update)
        self.assertRedirects(response, reverse('supports_settings'))
        self.support.refresh_from_db()
        self.assertEqual(self.support.name, "Updated Support")
        self.assertEqual(self.support.size, 54)
        self.assertEqual(self.support.price_one, 15)
        self.assertEqual(self.support.price_two, 25)
        self.assertEqual(self.support.price_three, 35)

        
    def test_view_create_support(self):
        support_info_for_create = {"name": "New Support", "size": 24, "price_one": 10, "price_two": 20, "price_three": 30}
        url = reverse('create_support')

        # Test without login
        response = self.client.get(url, support_info_for_create)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, "/")
        
        # Test with login but not superuser
        self.client.login(username=self.lambda_user.username, password='1234')
        response = self.client.get(url, support_info_for_create)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, "/")

        # Test with login and superuser
        self.client.login(username=self.superuser.username, password='1234')
        response = self.client.post(url, support_info_for_create)
        self.assertRedirects(response, reverse('supports_settings'))
        new_support = Supports.objects.get(name="New Support")
        self.assertEqual(new_support.size, 24)
        self.assertEqual(new_support.price_one, 10)
        self.assertEqual(new_support.price_two, 20)
        self.assertEqual(new_support.price_three, 30)


    def test_view_delete_support(self):
        url = reverse('delete_support', kwargs={'support_id': self.support.support_id})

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
        response = self.client.post(url)
        self.assertRedirects(response, reverse('supports_settings'))
        with self.assertRaises(Supports.DoesNotExist):
            Supports.objects.get(support_id=self.support.support_id)


class TestLaminateViews(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.superuser = UserFactory.create(is_superuser=True)
        cls.lambda_user = UserFactory.create()

        cls.laminated = LaminatedFactory.create()


    def test_view_laminated_setting(self):
        url = reverse('laminated_settings')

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


    def test_view_edit_laminate(self):
        url = reverse('edit_laminate', kwargs={"laminated_id" : self.laminated.laminated_id})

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


    def test_view_update_laminate(self):
        laminated_info_for_update = {"id": self.laminated.laminated_id, "name": "Updated Laminate"}
        url = reverse('update_laminate')

        # Test without login
        response = self.client.get(url, laminated_info_for_update)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, "/")
        
        # Test with login but not superuser
        self.client.login(username=self.lambda_user.username, password='1234')
        response = self.client.get(url, laminated_info_for_update)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, "/")

        # Test with login and superuser
        self.client.login(username=self.superuser.username, password='1234')
        response = self.client.post(url, laminated_info_for_update)
        self.assertRedirects(response, reverse('laminated_settings'))
        self.laminated.refresh_from_db()
        self.assertEqual(self.laminated.name, "Updated Laminate")

        
    def test_view_create_laminate(self):
        laminate_info_for_create = {"name": "New Laminate"}
        url = reverse('create_laminate')

        # Test without login
        response = self.client.post(url, laminate_info_for_create)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, "/")
        
        # Test with login but not superuser
        self.client.login(username=self.lambda_user.username, password='1234')
        response = self.client.post(url, laminate_info_for_create)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, "/")

        # Test with login and superuser
        self.client.login(username=self.superuser.username, password='1234')
        response = self.client.post(url, laminate_info_for_create)
        self.assertRedirects(response, reverse('laminated_settings'))
        new_laminate = Laminated.objects.get(name="New Laminate")
        self.assertEqual(new_laminate.name, "New Laminate")


    def test_view_delete_laminate(self):
        url = reverse('delete_laminate', kwargs={'laminated_id': self.laminated.laminated_id})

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
        response = self.client.post(url)
        self.assertRedirects(response, reverse('laminated_settings'))
        with self.assertRaises(Laminated.DoesNotExist):
            Laminated.objects.get(laminated_id=self.laminated.laminated_id)


class TestMaterialViews(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.superuser = UserFactory.create(is_superuser=True)
        cls.lambda_user = UserFactory.create()

        cls.material = LaminatedFactory.create()


    def test_view_laminated_setting(self):
        url = reverse('laminated_settings')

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


    def test_view_edit_laminate(self):
        url = reverse('edit_laminate', kwargs={"laminated_id" : self.laminated.laminated_id})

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


    def test_view_update_laminate(self):
        laminated_info_for_update = {"id": self.laminated.laminated_id, "name": "Updated Laminate"}
        url = reverse('update_laminate')

        # Test without login
        response = self.client.get(url, laminated_info_for_update)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, "/")
        
        # Test with login but not superuser
        self.client.login(username=self.lambda_user.username, password='1234')
        response = self.client.get(url, laminated_info_for_update)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, "/")

        # Test with login and superuser
        self.client.login(username=self.superuser.username, password='1234')
        response = self.client.post(url, laminated_info_for_update)
        self.assertRedirects(response, reverse('laminated_settings'))
        self.laminated.refresh_from_db()
        self.assertEqual(self.laminated.name, "Updated Laminate")

        
    def test_view_create_laminate(self):
        laminate_info_for_create = {"name": "New Laminate"}
        url = reverse('create_laminate')

        # Test without login
        response = self.client.post(url, laminate_info_for_create)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, "/")
        
        # Test with login but not superuser
        self.client.login(username=self.lambda_user.username, password='1234')
        response = self.client.post(url, laminate_info_for_create)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, "/")

        # Test with login and superuser
        self.client.login(username=self.superuser.username, password='1234')
        response = self.client.post(url, laminate_info_for_create)
        self.assertRedirects(response, reverse('laminated_settings'))
        new_laminate = Laminated.objects.get(name="New Laminate")
        self.assertEqual(new_laminate.name, "New Laminate")


    def test_view_delete_laminate(self):
        url = reverse('delete_laminate', kwargs={'laminated_id': self.laminated.laminated_id})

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
        response = self.client.post(url)
        self.assertRedirects(response, reverse('laminated_settings'))
        with self.assertRaises(Laminated.DoesNotExist):
            Laminated.objects.get(laminated_id=self.laminated.laminated_id)