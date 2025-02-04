from django.db import models

# Create your models here.
class State(models.Model):
    state_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=250)
    color = models.CharField(max_length=75, blank=True, null=True)
    priority = models.IntegerField(blank=True, null=True)
    order_item = models.IntegerField(blank=True, null=True)
    is_active = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'state'

        
class Supports(models.Model):
    support_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=250)
    size = models.IntegerField(blank=True, null=True)
    price_one = models.FloatField()
    price_two = models.FloatField(blank=True, null=True)
    price_three = models.FloatField(blank=True, null=True)
    linear_price = models.FloatField(blank=True, null=True)
    order_item = models.IntegerField(blank=True, null=True)
    is_active = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'supports'


class Laminated(models.Model):
    laminated_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=250)
    order_item = models.IntegerField(blank=True, null=True)
    is_active = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'laminated'


class Material(models.Model):
    material_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=250)
    price_one = models.FloatField(blank=True, null=True)
    price_two = models.FloatField(blank=True, null=True)
    order_item = models.IntegerField(blank=True, null=True)
    is_active = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'material'


class Preparation(models.Model):
    prepare_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=250)
    order_item = models.IntegerField(blank=True, null=True)
    is_active = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'preparation'



class AuthUser(models.Model):
    password = models.CharField(max_length=128)
    last_login = models.DateTimeField(blank=True, null=True)
    is_superuser = models.IntegerField()
    username = models.CharField(unique=True, max_length=150)
    first_name = models.CharField(max_length=150)
    last_name = models.CharField(max_length=150)
    email = models.CharField(max_length=254)
    is_staff = models.IntegerField()
    is_active = models.IntegerField()
    date_joined = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'auth_user'