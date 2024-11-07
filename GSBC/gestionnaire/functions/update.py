from ..models import OrderDescription, PurchaseOrder, Kind
from .delete import delete_image, delete_description
from .others import verifie_prices, convert_to_datetime, upload_picture
from .create import create_descriptions


def update_purchase_order(data, purchase_id):
    purchase_order = PurchaseOrder.objects.get(order_id=purchase_id)

    purchase_order.state_fk = data["state"]
    purchase_order.impression = convert_to_datetime(data["impression"])
    purchase_order.kind_fk = Kind.objects.get(name=data["kind"])
    purchase_order.appointment_date = convert_to_datetime(data["appointment_date"])
    purchase_order.delivery_date = convert_to_datetime(data["delivery_date"])
    purchase_order.customer = data["customer"]
    purchase_order.responsible = data["responsible"]
    purchase_order.email = data["email"]
    purchase_order.phone = data["phone"]
    purchase_order.order_number = data["orderNumber"]
    purchase_order.specification = data["specification"]
    purchase_order.info_by_fk = data["info_by"]
    purchase_order.made_by_fk = data["made_by"]
    purchase_order.prepare_by_fk = data["prepare_by"]
    purchase_order.all_verification = data["all_verification"]
    purchase_order.deposit = verifie_prices(data["deposit"])
    purchase_order.invoice_number = data["invoice_number"]
    purchase_order.total = data["total"]
    purchase_order.advised_by_fk = data["advised_by"]
    purchase_order.advised_date = convert_to_datetime(data["advised_date"])

    purchase_order.save()

    if data["images"] != "":
        update_images(data["images"], purchase_order)

    update_descriptions(data["descriptions"], purchase_order)


# This fonction create a new description en give all informations on the descriptions to deleted.
# Take 2 arguments (1- all descriptions, 2- purchase order object).
def update_descriptions(descriptions, purchase_order):
    all_actual_description_purchase_order = []
    all_description_purchase_order = OrderDescription.objects.filter(order_fk=purchase_order.order_id)

    for description in all_description_purchase_order:
        all_actual_description_purchase_order.append(description.description_id)

    all_id_update_description_purchase_order = []

    for description in descriptions:
        if description["description_id"] == 0:
            create_descriptions(purchase_order.order_id, description)
        else:
            all_id_update_description_purchase_order.append(int(description["description_id"]))

            description_to_update = OrderDescription.objects.get(description_id=description["description_id"])
            description_to_update.quantity = description["quantity"]
            description_to_update.unit_price = verifie_prices(description["unit_price"])
            description_to_update.subtotal = verifie_prices(description["subtotal"])
            description_to_update.description = description["description"]
            description_to_update.support_use_fk = description["support"]
            description_to_update.other_support_use_fk = description["other_support"]
            description_to_update.materiel_fk = description["material"]
            description_to_update.laminated_fk = description["laminated"]
            description_to_update.preparation_fk = description["preparation"]

            description_to_update.save()

    delete_description(all_actual_description_purchase_order, all_id_update_description_purchase_order)


def update_images(images, purchase_order):
    all_actual_image_in_bd = []
    image_to_update = purchase_order

    image_one = upload_picture(images[0])
    image_two = upload_picture(images[1])
    image_three = upload_picture(images[2])

    if image_one != None:
        all_actual_image_in_bd.append(purchase_order.image_one)
        image_to_update.image_one = image_one

    if image_two != None:
        all_actual_image_in_bd.append(purchase_order.image_two)
        image_to_update.image_two = image_two

    if image_three != None:
        all_actual_image_in_bd.append(purchase_order.image_three)
        image_to_update.image_three = image_three

    image_to_update.save()

    delete_image(all_actual_image_in_bd)