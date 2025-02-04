import factory
# from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password
from gestionnaire.models import AuthUser, Supports, Laminated, Material, Preparation, State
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


class StateFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = State
    
    name = factory.Faker("word")
    order_item = factory.Faker("random_int", min=0, max=17)
    is_active = True


class SupportFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Supports
    
    name = factory.Faker("word")
    price_one = factory.Faker("random_int", min=0, max=17)
    order_item = factory.Faker("random_int", min=0, max=17)
    is_active = True


class LaminatedFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Laminated
    
    name = factory.Faker("word")
    order_item = factory.Faker("random_int", min=0, max=17)
    is_active = True


class MaterialFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Material

    name = factory.Faker("word")
    order_item = factory.Faker("random_int", min=0, max=17)
    is_active = True


class PreparationFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Preparation

    name = factory.Faker("word")
    order_item = factory.Faker("random_int", min=0, max=17)
    is_active = True