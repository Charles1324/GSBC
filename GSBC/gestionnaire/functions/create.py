from ..models import OrderDescription, Kind, PurchaseOrder
from .others import verifie_prices, convert_to_datetime


# This fonction create a purchase order after the verification.
# Take 1 argument (1- all data).
def create_purchase_order(data):
    kind = Kind.objects.get(name=data["kind"])

    new_purchase_order = PurchaseOrder.objects.create(
        state_fk = data["state"],
        order_date = convert_to_datetime(data["reception"]),
        impression = convert_to_datetime(data["impression"]),
        kind_fk = kind,
        appointment_date = convert_to_datetime(data["appointment_date"]),
        delivery_date = convert_to_datetime(data["delivery_date"]),
        customer = data["customer"],
        responsible = data["responsible"],
        email = data["email"],
        phone = data["phone"],
        order_number = data["orderNumber"],
        specification = data["specification"],
        info_by_fk = data["info_by"],
        made_by_fk = data["made_by"],
        prepare_by_fk = data["prepare_by"],
        all_verification = data["all_verification"],
        deposit = verifie_prices(data["deposit"]),
        invoice_number = data["invoice_number"],
        total = data["total"],
        advised_by_fk = data["advised_by"],
        advised_date = convert_to_datetime(data["advised_date"]),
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
        support_use_fk = description["support"],
        other_support_use_fk = description["other_support"],
        materiel_fk = description["material"],
        laminated_fk = description["laminated"],
        preparation_fk = description["preparation"],
        unit_price = unit_price,
        subtotal = subtotal
    )