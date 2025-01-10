from django.test import TestCase
from .factories import UserFactory, PurchaseOrderFactory, StateFactory, KindFactory
from django.urls import reverse

# Create your tests here.
class TestGestionnaireViews(TestCase):
    def setUp(self) -> None:
        self.superuser = UserFactory(username="testuser", is_superuser=True, is_staff=True)
        # self.userlogin = UserFactory()

        self.state = StateFactory()
        self.kind = KindFactory()
        self.purchase_order = PurchaseOrderFactory(state_fk=self.state, kind_fk=self.kind, info_by_fk=self.superuser, all_verification=False)
    
    def test_view_show_personnal_purchase_order(self):
        url = reverse("home_all_personnal_purchase_order")

        # Test with no user connected
        response = self.client.get(url)
        self.assertEqual(response.status_code, 302)

        # Test with user connected and don't purchase order assign
        self.client.login(username="testuser", password="1234")
        response = self.client.get(url)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, "/allpurchaseorder/")

        # Test with user connected and with purchase order assign
        self.purchase_order.made_by_fk = self.superuser
        self.purchase_order.save()
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)

    
    def test_view_search_customer(self):
        url = reverse("search_customer")
        # print("**********")
        # print(response)
        # print("**********")

        # Test with no user connected
        response = self.client.post(url, {"customer" : self.purchase_order.customer, "state" : ""})
        self.assertEqual(response.status_code, 302)

        # Test with a user connected and search not found
        self.client.login(username="testuser", password="1234")
        response = self.client.post(url, {"customer" : "", "state" : ""})
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, "/allpurchaseorder/")

        # Test with a user connected and search found
        self.client.login(username="testuser", password="1234")
        response = self.client.post(url, {"customer" : self.purchase_order.customer, "state" : ""})
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, f"/search/{self.purchase_order.customer}/")