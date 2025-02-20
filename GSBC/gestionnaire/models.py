# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class AuthGroup(models.Model):
    name = models.CharField(unique=True, max_length=150)

    class Meta:
        managed = False
        db_table = 'auth_group'


class AuthGroupPermissions(models.Model):
    id = models.BigAutoField(primary_key=True)
    group_id = models.IntegerField()
    permission_id = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'auth_group_permissions'
        unique_together = (('group_id', 'permission_id'),)


class AuthPermission(models.Model):
    name = models.CharField(max_length=255)
    content_type_id = models.IntegerField()
    codename = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'auth_permission'
        unique_together = (('content_type_id', 'codename'),)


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


class AuthUserGroups(models.Model):
    id = models.BigAutoField(primary_key=True)
    user_id = models.IntegerField()
    group_id = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'auth_user_groups'
        unique_together = (('user_id', 'group_id'),)


class AuthUserUserPermissions(models.Model):
    id = models.BigAutoField(primary_key=True)
    user_id = models.IntegerField()
    permission_id = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'auth_user_user_permissions'
        unique_together = (('user_id', 'permission_id'),)


class DjangoAdminLog(models.Model):
    action_time = models.DateTimeField()
    object_id = models.TextField(blank=True, null=True)
    object_repr = models.CharField(max_length=200)
    action_flag = models.PositiveSmallIntegerField()
    change_message = models.TextField()
    content_type_id = models.IntegerField(blank=True, null=True)
    user_id = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'django_admin_log'


class DjangoContentType(models.Model):
    app_label = models.CharField(max_length=100)
    model = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'django_content_type'
        unique_together = (('app_label', 'model'),)


class DjangoMigrations(models.Model):
    id = models.BigAutoField(primary_key=True)
    app = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    applied = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'django_migrations'


class DjangoSession(models.Model):
    session_key = models.CharField(primary_key=True, max_length=40)
    session_data = models.TextField()
    expire_date = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'django_session'


class FinalVerifications(models.Model):
    order_fk = models.IntegerField()
    check_dimensions = models.BooleanField(default=False)
    check_annoying_elements = models.BooleanField(default=False)
    customer_approval = models.BooleanField(default=False)
    overlap = models.BooleanField(default=False)
    bleed = models.BooleanField(default=False)
    quality_picture_and_logo = models.BooleanField(default=False)
    name_tiles = models.BooleanField(default=False)
    good_material = models.BooleanField(default=False)
    test_print = models.BooleanField(default=False)
    detailed_plan = models.BooleanField(default=False)
    clear_purchase_order = models.BooleanField(default=False)
    backup_in_right_place = models.BooleanField(default=False)

    class Meta:
        managed = False
        db_table = 'final_verifications'


class Images(models.Model):
    image_id = models.AutoField(primary_key=True)
    order_fk = models.IntegerField()
    path = models.CharField(max_length=250)
    name = models.CharField(max_length=250, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'images'


class Kind(models.Model):
    kind_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=250)
    name_fr = models.CharField(max_length=250, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'kind'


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


class Notifications(models.Model):
    notif_id = models.AutoField(primary_key=True)
    user_fk = models.IntegerField()
    order_fk = models.IntegerField()
    message = models.CharField(max_length=255)
    is_read = models.IntegerField()
    created_at = models.DateField()

    class Meta:
        managed = False
        db_table = 'notifications'


class OrderDescription(models.Model):
    description_id = models.AutoField(primary_key=True)
    order_fk = models.IntegerField()
    quantity = models.IntegerField()
    description = models.TextField()
    unit_price = models.FloatField(blank=True, null=True)
    subtotal = models.FloatField(blank=True, null=True)
    support_use_fk = models.ForeignKey('Supports', models.DO_NOTHING, db_column='support_use_fk', blank=True, null=True)
    other_support_use_fk = models.ForeignKey('Supports', models.DO_NOTHING, db_column='other_support_use_fk', related_name='orderdescription_other_support_use_fk_set', blank=True, null=True)
    materiel_fk = models.ForeignKey(Material, models.DO_NOTHING, db_column='materiel_fk', blank=True, null=True)
    laminated_fk = models.ForeignKey(Laminated, models.DO_NOTHING, db_column='laminated_fk', blank=True, null=True)
    preparation_fk = models.ForeignKey('Preparation', models.DO_NOTHING, db_column='preparation_fk', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'order_description'


class Preparation(models.Model):
    prepare_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=250)
    order_item = models.IntegerField(blank=True, null=True)
    is_active = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'preparation'


class PurchaseOrder(models.Model):
    order_id = models.AutoField(primary_key=True)
    state_fk = models.ForeignKey('State', models.DO_NOTHING, db_column='state_fk')
    cancel_reason = models.CharField(max_length=250, blank=True, null=True)
    order_date = models.DateField()
    impression = models.DateField(blank=True, null=True)
    kind_fk = models.ForeignKey(Kind, models.DO_NOTHING, db_column='kind_fk')
    appointment_date = models.DateField(blank=True, null=True)
    delivery_date = models.DateField(blank=True, null=True)
    customer = models.CharField(max_length=150)
    responsible = models.CharField(max_length=150, blank=True, null=True)
    email = models.CharField(max_length=250, blank=True, null=True)
    phone = models.CharField(max_length=14)
    order_number = models.CharField(max_length=100, blank=True, null=True)
    no_stock = models.CharField(max_length=100, blank=True, null=True)
    specification = models.CharField(max_length=750, blank=True, null=True)
    preparation_fk = models.ForeignKey(Preparation, models.DO_NOTHING, db_column='preparation_fk', blank=True, null=True)
    info_by_fk = models.ForeignKey(AuthUser, models.DO_NOTHING, db_column='info_by_fk')
    made_by_fk = models.ForeignKey(AuthUser, models.DO_NOTHING, db_column='made_by_fk', related_name='purchaseorder_made_by_fk_set', blank=True, null=True)
    prepare_by_fk = models.ForeignKey(AuthUser, models.DO_NOTHING, db_column='prepare_by_fk', related_name='purchaseorder_prepare_by_fk_set', blank=True, null=True)
    all_verification = models.IntegerField()
    deposit = models.FloatField(blank=True, null=True)
    invoice_number = models.TextField(blank=True, null=True)
    total = models.FloatField(blank=True, null=True)
    advised_by_fk = models.ForeignKey(AuthUser, models.DO_NOTHING, db_column='advised_by_fk', related_name='purchaseorder_advised_by_fk_set', blank=True, null=True)
    advised_date = models.DateField(blank=True, null=True)
    image_one = models.FileField(upload_to='images/', blank=True, null=True)
    image_two = models.FileField(upload_to='images/', blank=True, null=True)
    image_three = models.FileField(upload_to='images/', blank=True, null=True)
    is_invoice = models.IntegerField()
    is_open = models.IntegerField()


    class Meta:
        managed = False
        db_table = 'purchase_order'


class State(models.Model):
    state_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=250)
    color = models.CharField(max_length=75, blank=True, null=True)
    priority = models.IntegerField(blank=True, null=True)
    order_item = models.IntegerField(blank=True, null=True)
    is_finish_order = models.IntegerField(blank=True, null=True)
    is_cancel_order = models.IntegerField(blank=True, null=True)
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
