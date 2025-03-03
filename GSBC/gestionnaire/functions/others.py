from django.core.paginator import Paginator
from django.conf import settings
from datetime import datetime

import uuid
import os

from gestionnaire.models import Notifications, PurchaseOrder

# This fonction is use for verifi is a format of price is good and return a price in float format, otherwise the value return y a function is "0".
# Take 1 argument (1- one price).
def verifie_prices(price):
        if "," in price:
            price = price.replace(",", ".").strip()

        try:
            return float(price)
        except:
            return 0
        

# This function is use for convert a date in string to datetime format "YYYY-mm-dd" and return this otherwise return None.
def convert_to_datetime(date):      
        try:
            if date == "":
                return None
            else:
                return datetime.strptime(date, "%Y-%m-%d")
        except ValueError:
            print("****************************")
            print("Error in convert_to_datetime")
            print("****************************")


# This function is use for calculed a total price and return a price.
# Take 1 argument (1- All subtotals for one purchase order).
def calcul_total(subtotals):    
    total = 0.0

    for subtotal in subtotals:
        if subtotal != "":
            total = total + float(subtotal)

    return total


def upload_picture(picture):
    if picture != "":
        file_extension = os.path.splitext(picture.name)[1]
        new_filename = f"{uuid.uuid1()}{file_extension}"
        file_path = os.path.join(settings.MEDIA_ROOT, new_filename)

        try:
            with open(file_path, "wb") as destination:
                for chunk in picture.chunks():
                    destination.write(chunk)
            
            return new_filename
        except Exception as e:
            print(f"Une erreur est survenur lors de l'enregistrement de l'image. :: {e}")
    else:
        return None
    

def send_notification(my_user, user, purchase_id, message):

    order = PurchaseOrder.objects.get(order_id=purchase_id)

    match message:
        case "modif":
            message = f"Le bon de commande de {order.customer} a été modifié par {my_user.first_name} {my_user.last_name}."
        case "assign":
            message = f"Le bon de commande de {order.customer} vous as été assigné."

    Notifications.objects.create(
        user_fk = user,
        order_fk = purchase_id,
        message = message,
        is_read = False,
        created_at = datetime.now(),
    )


def pagination(base_query, request):
    PAGE_SIZE = 13
    page_number = request.GET.get("page", 1)

    paginator = Paginator(base_query, PAGE_SIZE)
    page_obj = paginator.get_page(page_number)
    

    return page_obj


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