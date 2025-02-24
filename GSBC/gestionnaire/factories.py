import factory
# from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password
from gestionnaire.models import PurchaseOrder, State, Kind, AuthUser, OrderDescription, Supports, Laminated, Material, Preparation, FinalVerifications, Notifications
from django.utils import timezone

class UserFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = AuthUser
    
    username = factory.Faker("user_name")
    email = factory.Faker("email")
    first_name = factory.Faker("first_name")
    last_name = factory.Faker("last_name")
    password = factory.LazyFunction(lambda: make_password('1234'))
    is_superuser = False
    is_staff = False
    is_active = True
    date_joined = timezone.now()


class PurchaseOrderFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = PurchaseOrder
    
    state_fk = 0
    order_date = timezone.now()
    customer = factory.Faker("first_name")
    phone = factory.Faker("phone_number")
    is_invoice = False
    is_open = False


class StateFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = State

    name = factory.Faker("user_name")
    is_active = True


class KindFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Kind
    
    name = factory.Faker("first_name")


class OrderDescriptionFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = OrderDescription
    
    quantity = 1
    description = factory.Faker("text", max_nb_chars=100)


class SupportFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Supports
    
    name = factory.Faker("user_name")
    price_one = 16
    is_active = True


class LaminatedFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Laminated
    
    name = factory.Faker("user_name")
    is_active = True


class MaterialFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Material
    
    name = factory.Faker("user_name")
    is_active = True


class PreparationFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Preparation
    
    name = factory.Faker("user_name")
    is_active = True


class FinalVerificationsFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = FinalVerifications


class NotificationFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Notifications
    
    is_read = False
    created_at = timezone.now()