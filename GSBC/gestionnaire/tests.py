from django.test import TestCase
from .factories import *
from django.urls import reverse

from random import Random

SUCCESS_MESSAGE_LEVEL = 25
ERROR_MESSAGE_LEVEL = 40

# Create your tests here.
class TestGestionnaireViews(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.superuser = UserFactory(is_superuser=True, is_staff=True)
        cls.user = UserFactory(is_superuser=False, is_staff=True)
        cls.users = UserFactory.create_batch(2)

        cls.ORDER_CANCEL_FK = StateFactory(name="Cancel", is_finish_order=False, is_cancel_order=True)
        cls.ORDER_FINISH_FK = StateFactory(name="Finish", is_finish_order=True, is_cancel_order=False)

        cls.states = StateFactory.create_batch(7)
        cls.kind = KindFactory()
        cls.purchases_orders_not_assign = PurchaseOrderFactory.create_batch(10, state_fk=cls.states[0], kind_fk=cls.kind, info_by_fk=cls.superuser, all_verification=False)
        cls.purchases_orders_assing = PurchaseOrderFactory.create_batch(10, state_fk=cls.states[0], kind_fk=cls.kind, info_by_fk=cls.superuser, made_by_fk=cls.user, all_verification=False)
        cls.purchase_order = PurchaseOrderFactory(state_fk=cls.states[0], kind_fk=cls.kind, info_by_fk=cls.superuser, all_verification=False)
        cls.order_description = OrderDescriptionFactory(order_fk=cls.purchase_order.order_id)
        cls.final_verifications = FinalVerificationsFactory(order_fk=cls.purchase_order.order_id)

        cls.notifications = NotificationFactory.create_batch(3, order_fk=cls.purchase_order.order_id, user_fk=cls.superuser.id, message="POTATO IS AWSOME")

        cls.supports = SupportFactory.create_batch(3)
        cls.laminateds = LaminatedFactory.create_batch(3)
        cls.materials = MaterialFactory.create_batch(3)
        cls.preparations = PreparationFactory.create_batch(3)
    

    def test_view_show_purchase_order(self):
        url = reverse("home_all_personnal_purchase_order")

        # Test with no user connected
        response = self.client.get(url)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, "/accounts/login/?next=/")

        # All purchase order
        # Test with user connected and don't purchase order assign
        self.client.login(username=self.superuser.username, password="1234")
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
        self.client.login(username=self.superuser.username, password="1234")
        response = self.client.post(url, {"customer" : "", "state" : ""})
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, "/allpurchaseorder/")

        # Test with a user connected and search found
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
        self.client.login(username=self.superuser.username, password="1234")
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)


    def test_view_edit_purchase_order(self):
        url = reverse("edit_purchase_order", kwargs={"purchase_id" : self.purchase_order.order_id})

        # Test with no user connected
        response = self.client.get(url)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, f"/accounts/login/?next=/editpurchaseorder/{self.purchase_order.order_id}")

        # Test with user connected
        self.client.login(username=self.superuser.username, password="1234")
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)


    def test_view_new_purchase_order(self):
        url = reverse("new_purchase_order")

        # Test with no user connected
        response = self.client.get(url)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, "/accounts/login/?next=/newpurchaseorder/")

        # Test with user connected
        self.client.login(username=self.superuser.username, password="1234")
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)


    def test_verifie_purchase_order(self):
        url = reverse("verifie_purchase_order_info")

        data = {
            "my_user" : self.users[0],
            "purchase_order_id" : self.purchase_order.order_id,
            "reception" : "2025-10-10",
            "impression" : "2025-10-10",
            "states" : self.states[0].state_id,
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
            "order_number" : "test",
            "no_stock" : "test",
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
            "is_invoice" : 0,
            "quantity[]" : self.order_description.quantity,
            "unit_price[]" : 2,
            "subtotal[]" : 2,
            "support[]" : self.supports[0].support_id,
            "other_support[]" : self.supports[0].support_id,
            "material[]" : self.materials[0].material_id,
            "laminate[]" : self.laminateds[0].laminated_id,
            "preparation[]" : self.preparations[0].prepare_id,
        }
        
        from django.contrib.messages import get_messages

        # --- Test for CREATE of purchase order ---
        # -- With Error --
        # Test with no user connected
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, "/accounts/login/?next=/verifieinfo/")

        # Test with user connected
        self.client.login(username=self.superuser.username, password="1234")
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
        self.client.login(username=self.superuser.username, password="1234")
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
        self.client.login(username=self.superuser.username, password="1234")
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
        self.client.login(username=self.superuser.username, password="1234")
        response = self.client.post(url, data)
        msgs = list(get_messages(response.wsgi_request))
        self.assertEqual(msgs[0].level, SUCCESS_MESSAGE_LEVEL)


    def test_view_cancel_purchase_order_ajax(self):
        url = reverse("cancel_purchase_order_ajax")

        data = {
            "purchase_id" : self.purchase_order.order_id,
            "reason" : "I love potatoes <3",
            "show_all_order" : "1",
            "current_page" : 1,
        }

        # Test with no user connected
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, "/accounts/login/?next=/cancelorderajax/")

        # Test with user connected
        self.client.login(username=self.user.username, password="1234")

        # Test get all PO
        response = self.client.post(url, data)
        response_data = response.json()
        total_po_get = len(response_data["orders"])
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response['Content-Type'], 'application/json')
        self.assertEqual(total_po_get, 13)

        data["purchase_id"] = self.purchases_orders_assing[0].order_id
        data["show_all_order"] = ""

        # Test get assign PO
        response = self.client.post(url, data)
        response_data = response.json()
        total_po_get = len(response_data["orders"])
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response['Content-Type'], 'application/json')
        self.assertEqual(total_po_get, 9)


    def test_view_delete_notification_ajax(self):
        url = reverse("delete_notification_ajax")

        data = {
            "notif_id" : self.notifications[0].notif_id,
        }

        # Test with no user connected
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, "/accounts/login/?next=/deletenotification/")

        # Test with user connected
        self.client.login(username=self.superuser.username, password="1234")

        # Test get all PO
        response = self.client.post(url, data)
        response_data = response.json()
        total_notif_get = len(response_data["notifications"])
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response['Content-Type'], 'application/json')
        self.assertEqual(total_notif_get, 2)

    
    def test_create_notification(self):
        from gestionnaire.functions.others import send_notification

        my_user = self.users[0]
        user_fk = self.users[1].id
        purchase_id = self.purchase_order.order_id
        message = "modif"

        send_notification(my_user, user_fk, purchase_id, message)

        notification_test = Notifications.objects.filter(user_fk=user_fk)
        self.assertEqual(len(notification_test), 1)


    def test_save_picture(self):
        from gestionnaire.functions.others import upload_picture

        picture = self.purchase_order.image
        new_filename = upload_picture(picture)

        self.assertIsNotNone(new_filename)