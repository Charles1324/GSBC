from django.test import TestCase
from django.contrib import messages
from .factories import *
from django.urls import reverse
from django.utils import timezone

SUCCESS_MESSAGE_LEVEL = 25
ERROR_MESSAGE_LEVEL = 40

# Create your tests here.
class TestGestionnaireViews(TestCase):
    def setUp(self) -> None:
        self.superuser = UserFactory(username="testuser", is_superuser=True, is_staff=True)
        self.users = UserFactory.create_batch(2)

        self.states = StateFactory.create_batch(4)
        self.kind = KindFactory()
        self.purchase_order = PurchaseOrderFactory(state_fk=self.states[0], kind_fk=self.kind, info_by_fk=self.superuser, all_verification=False)
        self.order_description = OrderDescriptionFactory(order_fk=self.purchase_order.order_id)

        self.supports = SupportFactory.create_batch(3)
        self.laminateds = LaminatedFactory.create_batch(3)
        self.materials = MaterialFactory.create_batch(3)
        self.preparations = PreparationFactory.create_batch(3)
    

    def test_view_show_purchase_order(self):
        url = reverse("home_all_personnal_purchase_order")

        # Test with no user connected
        response = self.client.get(url)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, "/accounts/login/?next=/")

        # All purchase order
        # Test with user connected and don't purchase order assign
        self.client.login(username="testuser", password="1234")
        response = self.client.get(url)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, "/allpurchaseorder/")

        # All personnal purchase order
        # Test with user connected and with purchase order assign
        self.purchase_order.made_by_fk = self.superuser
        self.purchase_order.save()
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)

        # Test all cancel purchase order
        url = reverse("home_all_cancel_purchase_order")
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)

        # Test all finished purchase order
        url = reverse("home_all_finish_purchase_order")
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)

    
    def test_view_search_customer(self):
        url = reverse("search_customer")

        # Test with no user connected
        response = self.client.post(url, {"customer" : self.purchase_order.customer, "state" : ""})
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, "/accounts/login/?next=/searchcustomer/")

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

    
    def test_view_detail_purchase_order(self):
        url = reverse("view_purchase_order", kwargs={"purchase_id" : self.purchase_order.order_id})

        # Test with no user connected
        response = self.client.get(url)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, f"/accounts/login/?next=/viewpurchaseorder/{self.purchase_order.order_id}")

        # Test with user connected
        self.client.login(username="testuser", password="1234")
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)


    def test_view_edit_purchase_order(self):
        url = reverse("edit_purchase_order", kwargs={"purchase_id" : self.purchase_order.order_id})

        # Test with no user connected
        response = self.client.get(url)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, f"/accounts/login/?next=/editpurchaseorder/{self.purchase_order.order_id}")

        # Test with user connected
        self.client.login(username="testuser", password="1234")
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)


    def test_view_new_purchase_order(self):
        url = reverse("new_purchase_order")

        # Test with no user connected
        response = self.client.get(url)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, "/accounts/login/?next=/newpurchaseorder/")

        # Test with user connected
        self.client.login(username="testuser", password="1234")
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)


    def test_verifie_purchase_order(self):
        url = reverse("verifie_purchase_order_info")

        data = {
            "my_user" : self.users[0],
            "purchase_order_id" : self.purchase_order.order_id,
            "reception" : "2025-10-10",
            "impression" : "2025-10-10",
            "states" : self.states[0].name,
            "supports" : self.supports,
            "laminates" : self.laminateds,
            "materials" : self.materials,
            "preparations" : self.preparations,
            "all_user" : self.users,
            "all_verification" : True,
            "order_id" : self.purchase_order.order_id,
            "state_fk" : self.purchase_order.state_fk,
            "kind" : self.purchase_order.kind_fk.name,
            "appointment_date" : "2025-10-10",
            "delivery_date" : "2025-10-10",
            "customer" : self.purchase_order.customer,
            "responsible" : "test",
            "email" : "test",
            "phone" : self.purchase_order.phone,
            "orderNumber" : "test",
            "specification" : "test",
            "information_by" : 1,
            "made_by" : 1,
            "prepare_by" : 1,
            "advised_by" : 1,
            "advised_date" : "2025-10-10",
            "deposit" : "test",
            "invoice_number" : "test",
            "total" : "test",
            "image_one" : "test.jpg",
            "image_two" : "test.jpg",
            "image_three" : "test.jpg",
            # "id[]" : self.order_description.description_id,
            "quantity[]" : self.order_description.quantity,
            "unit_price[]" : 2,
            "subtotal[]" : 2,
            # "description[]" : self.order_description.description,
            "support[]" : self.supports[0].name,
            "other_support[]" : self.supports[0].name,
            "material[]" : self.materials[0].name,
            "laminate[]" : self.laminateds[0].name,
            "preparation[]" : self.preparations[0].name,
        }
        
        from django.contrib.messages import get_messages

        # --- Test for CREATE of purchase order ---
        # -- With Error --
        # Test with no user connected
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, "/accounts/login/?next=/verifieinfo/")

        # Test with user connected
        self.client.login(username="testuser", password="1234")
        response = self.client.post(url, data)
        msgs = list(get_messages(response.wsgi_request))
        self.assertEqual(msgs[0].level, ERROR_MESSAGE_LEVEL)

        self.client.logout()

        # -- With Success --
        data["description[]"] = self.order_description.description

        # Test with no user connected
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, "/accounts/login/?next=/verifieinfo/")

        # Test with user connected
        self.client.login(username="testuser", password="1234")
        response = self.client.post(url, data)
        msgs = list(get_messages(response.wsgi_request))
        self.assertEqual(msgs[0].level, SUCCESS_MESSAGE_LEVEL)

        self.client.logout()

        # --- Test for UPDATE of purchase order ---
        # -- With Error --
        data["appointment_date"] = ""
        # Test with no user connected
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, "/accounts/login/?next=/verifieinfo/")

        # Test with user connected
        self.client.login(username="testuser", password="1234")
        response = self.client.post(url, data)
        msgs = list(get_messages(response.wsgi_request))
        self.assertEqual(msgs[0].level, ERROR_MESSAGE_LEVEL)

        self.client.logout()

        # -- With Success --
        data["appointment_date"] = "2025-10-10"

        # Test with no user connected
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, "/accounts/login/?next=/verifieinfo/")

        # Test with user connected
        self.client.login(username="testuser", password="1234")
        response = self.client.post(url, data)
        msgs = list(get_messages(response.wsgi_request))
        self.assertEqual(msgs[0].level, SUCCESS_MESSAGE_LEVEL)


    def test_view_cancel_purchase_order(self):
        url = reverse("cancel_purchase_order", kwargs={"purchase_id" : self.purchase_order.order_id})

        # Test with no user connected
        response = self.client.get(url)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, f"/accounts/login/?next=/cancelpurchaseorder/{self.purchase_order.order_id}")

        # Test with user connected
        self.client.login(username="testuser", password="1234")
        response = self.client.get(url)
        purchase_order = PurchaseOrder.objects.get(order_id=self.purchase_order.order_id)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, "/")
        self.assertNotEqual(purchase_order.state_fk.state_id, self.states[0])