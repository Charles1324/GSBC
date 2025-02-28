from ..models import OrderDescription, PurchaseOrder, Kind, FinalVerifications
from .delete import delete_image, delete_description
from .others import verifie_prices, convert_to_datetime, upload_picture, send_notification
from .create import create_descriptions, create_final_verification

from django.conf import settings


def update_purchase_order(data, purchase_id):
    purchase_order = PurchaseOrder.objects.get(order_id=purchase_id)

    if purchase_order.made_by_fk != None:
        if data["my_user"].id != purchase_order.made_by_fk.id:
            if purchase_order.made_by_fk != None and purchase_order.made_by_fk == data["purchase_order"]["made_by"]:
                user = purchase_order.made_by_fk.id
                send_notification(data["my_user"], user, purchase_id, "modif")
    
    if data["purchase_order"]["made_by"] != None and data["purchase_order"]["made_by"] != purchase_order.made_by_fk:
        if data["my_user"].id != data["purchase_order"]["made_by"].id:
            user = data["purchase_order"]["made_by"].id
            send_notification(data["my_user"], user, purchase_id, "assign")

    purchase_order.state_fk = data["purchase_order"]["state_fk"]
    purchase_order.impression = convert_to_datetime(data["impression"])
    purchase_order.kind_fk = Kind.objects.get(name=data["purchase_order"]["kind"])
    purchase_order.appointment_date = convert_to_datetime(data["purchase_order"]["appointment_date"])
    purchase_order.delivery_date = convert_to_datetime(data["purchase_order"]["delivery_date"])
    purchase_order.customer = data["purchase_order"]["customer"]
    purchase_order.responsible = data["purchase_order"]["responsible"]
    purchase_order.email = data["purchase_order"]["email"]
    purchase_order.phone = data["purchase_order"]["phone"]
    purchase_order.order_number = data["purchase_order"]["order_number"]
    purchase_order.no_stock = data["purchase_order"]["no_stock"]
    purchase_order.specification = data["purchase_order"]["specification"]
    purchase_order.info_by_fk = data["purchase_order"]["info_by"]
    purchase_order.made_by_fk = data["purchase_order"]["made_by"]
    purchase_order.prepare_by_fk = data["purchase_order"]["prepare_by"]
    purchase_order.all_verification = data["all_verification"]
    purchase_order.deposit = verifie_prices(data["purchase_order"]["deposit"])
    purchase_order.invoice_number = data["purchase_order"]["invoice_number"]
    purchase_order.total = data["purchase_order"]["total"]
    purchase_order.advised_by_fk = data["purchase_order"]["advised_by"]
    purchase_order.advised_date = convert_to_datetime(data["purchase_order"]["advised_date"])

    purchase_order.save()

    purchase_order = PurchaseOrder.objects.get(order_id=purchase_id)

    update_final_verifications(data["all_checked_verifications"], purchase_order)

    if data["images"] != "":
        update_images(data["images"], purchase_order)

    update_descriptions(data["descriptions"], purchase_order)


def update_final_verifications(all_checked_verifications, purchase_order):

    try:
        final_verifications = FinalVerifications.objects.get(order_fk=purchase_order.order_id)

        final_verifications.check_dimensions = all_checked_verifications["check_dimensions"]
        final_verifications.check_annoying_elements = all_checked_verifications["check_annoying_elements"]
        final_verifications.customer_approval = all_checked_verifications["customer_approval"]
        final_verifications.overlap = all_checked_verifications["overlap"]
        final_verifications.bleed = all_checked_verifications["bleed"]
        final_verifications.quality_picture_and_logo = all_checked_verifications["quality_picture_and_logo"]
        final_verifications.name_tiles = all_checked_verifications["name_tiles"]
        final_verifications.good_material = all_checked_verifications["good_material"]
        final_verifications.test_print = all_checked_verifications["test_print"]
        final_verifications.detailed_plan = all_checked_verifications["detailed_plan"]
        final_verifications.clear_purchase_order = all_checked_verifications["clear_purchase_order"]
        final_verifications.backup_in_right_place = all_checked_verifications["backup_in_right_place"]

        final_verifications.save()
    except FinalVerifications.DoesNotExist:
        create_final_verification(purchase_order.order_id, all_checked_verifications)


# This fonction create a new description en give all informations on the descriptions to deleted.
# Take 2 arguments (1- all descriptions, 2- purchase order object).
def update_descriptions(descriptions, purchase_order):
    all_actual_description_purchase_order = []
    all_description_purchase_order = OrderDescription.objects.filter(order_fk=purchase_order.order_id)

    for description in all_description_purchase_order:
        all_actual_description_purchase_order.append(description.description_id)

    all_id_update_description_purchase_order = []

    for description in descriptions:
        if description["description_id"] == "0" or description["description_id"] == 0:
            create_descriptions(purchase_order.order_id, description)
        else:
            all_id_update_description_purchase_order.append(int(description["description_id"]))

            description_to_update = OrderDescription.objects.get(description_id=description["description_id"])
            description_to_update.quantity = description["quantity"]
            description_to_update.unit_price = verifie_prices(description["unit_price"])
            description_to_update.subtotal = verifie_prices(description["subtotal"])
            description_to_update.description = description["description"]
            description_to_update.support_use_fk = description["support_use_fk"]
            description_to_update.other_support_use_fk = description["other_support_use_fk"]
            description_to_update.materiel_fk = description["materiel_fk"]
            description_to_update.laminated_fk = description["laminated_fk"]
            description_to_update.preparation_fk = description["preparation_fk"]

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

    compress_image(image_one)
    compress_image(image_two)
    compress_image(image_three)


def compress_image(image_name):
    from PIL import Image
    import os   

    if image_name != None:
        DEFAULT_MAX_IMAGE_PIXELS = 89478485
        Image.MAX_IMAGE_PIXELS = 1000000000
        image_path = os.path.join(settings.MEDIA_ROOT, image_name)
        
        try:
            im = Image.open(image_path)

            if (im.width * im.height) > DEFAULT_MAX_IMAGE_PIXELS:
                new_width = int(im.width / 10)
                new_height = int(im.height / 10)
            else:
                new_width = int(im.width / 5)
                new_height = int(im.height / 5)
            
            im_resized = im.resize((new_width, new_height))
            output_path = os.path.join(settings.MEDIA_ROOT, image_name)  # Utilise MEDIA_ROOT
            im_resized.save(output_path, quality=72)                

        except Image.DecompressionBombError:
            print("*************************************************************************************************")
            print("Erreur :: update.py/compress_image :: L'image dépasse la limite des pixels autorisés par Pillow.")
            print("*************************************************************************************************")
        except Exception as e:
            print("*************************************************************************************************")
            print(f"Erreur :: update.py/compress_image :: Une erreur s'est produite lors de l'ouverture de l'image : {e}")
            print("*************************************************************************************************")