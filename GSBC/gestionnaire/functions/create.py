from ..models import OrderDescription, Kind, PurchaseOrder, FinalVerifications
from .others import verifie_prices, convert_to_datetime, upload_picture, compress_image


# This fonction create a purchase order after the verification.
# Take 1 argument (1- all data).
def create_purchase_order(data):
    kind = Kind.objects.filter(name=data["purchase_order"]["kind"]).first()
    purchase_order = data["purchase_order"]
    all_checked_verification = data["all_checked_verifications"]

    image_one = None
    image_two = None
    image_three = None

    if data["images"] != "":
        image_one = upload_picture(data["images"][0])
        image_two = upload_picture(data["images"][1])
        image_three = upload_picture(data["images"][2])
        compress_image(image_one)
        compress_image(image_two)
        compress_image(image_three)

    new_purchase_order = PurchaseOrder.objects.create(
        state_fk = purchase_order["state_fk"],
        order_date = convert_to_datetime(data["reception"]),
        impression = convert_to_datetime(data["impression"]),
        kind_fk = kind,
        appointment_date = convert_to_datetime(purchase_order["appointment_date"]),
        delivery_date = convert_to_datetime(purchase_order["delivery_date"]),
        customer = purchase_order["customer"],
        responsible = purchase_order["responsible"],
        email = purchase_order["email"],
        phone = purchase_order["phone"],
        order_number = purchase_order["order_number"],
        no_stock = purchase_order["no_stock"],
        specification = purchase_order["specification"],
        info_by_fk = purchase_order["info_by"],
        made_by_fk = purchase_order["made_by"],
        prepare_by_fk = purchase_order["prepare_by"],
        all_verification = data["all_verification"],
        deposit = verifie_prices(purchase_order["deposit"]),
        invoice_number = purchase_order["invoice_number"],
        total = purchase_order["total"],
        advised_by_fk = purchase_order["advised_by"],
        advised_date = convert_to_datetime(purchase_order["advised_date"]),
        image_one = image_one,
        image_two = image_two,
        image_three = image_three,
        is_invoice = False,
        is_open = False,
    )

    create_final_verification(new_purchase_order.order_id, all_checked_verification)

    for description in data["descriptions"]:
        create_descriptions(new_purchase_order.order_id, description)


def create_final_verification(order_id, all_checked_verification):

    try:
        FinalVerifications.objects.create(
            order_fk = order_id,
            check_dimensions = all_checked_verification["check_dimensions"],
            check_annoying_elements = all_checked_verification["check_annoying_elements"],
            customer_approval = all_checked_verification["customer_approval"],
            overlap = all_checked_verification["overlap"],
            bleed = all_checked_verification["bleed"],
            quality_picture_and_logo = all_checked_verification["quality_picture_and_logo"],
            name_tiles = all_checked_verification["name_tiles"],
            good_material = all_checked_verification["good_material"],
            test_print = all_checked_verification["test_print"],
            detailed_plan = all_checked_verification["detailed_plan"],
            clear_purchase_order = all_checked_verification["clear_purchase_order"],
            backup_in_right_place = all_checked_verification["backup_in_right_place"],
        )
    except Exception as e:
        print(f"create.py - Error in creation if final verification :: {e}")


# This fonction create a new descriptions.
# Take 2 arguments (1- purchase order id, 2- one description to add in bd).
def create_descriptions(order_id, description):
    unit_price = verifie_prices(description["unit_price"])
    subtotal = verifie_prices(description["subtotal"])
    
    OrderDescription.objects.create(
        order_fk = order_id,
        quantity = description["quantity"],
        description = description["description"],
        support_use_fk = description["support_use_fk"],
        other_support_use_fk = description["other_support_use_fk"],
        materiel_fk = description["materiel_fk"],
        laminated_fk = description["laminated_fk"],
        preparation_fk = description["preparation_fk"],
        unit_price = unit_price,
        subtotal = subtotal
    )