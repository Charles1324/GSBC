from ..models import OrderDescription, Kind, PurchaseOrder
from .others import verifie_prices, convert_to_datetime


# This fonction create a purchase order after the verification.
# Take 1 argument (1- all data).
def create_purchase_order(data):
    kind = Kind.objects.get(name=data["purchase_order"]["kind"])
    purchase_order = data["purchase_order"]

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
        image_one = data["images"][0] if data["images"] != "" else "",
        image_two = data["images"][1] if data["images"] != "" else "",
        image_three = data["images"][2] if data["images"] != "" else "",
    )

    for description in data["descriptions"]:
        create_descriptions(new_purchase_order.order_id, description)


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