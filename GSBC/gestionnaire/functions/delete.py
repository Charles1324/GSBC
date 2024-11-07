from ..models import OrderDescription
from django.conf import settings
import os

# This fonction is here for delete a description.
# Take 2 arguments (1- actual descriptions id in bd, 2- all description id to conserve in bd).
def delete_description(all_actual_description_id, all_id_updated_description):
    for description_id in all_actual_description_id:
        if description_id not in all_id_updated_description:
            description_to_delete = OrderDescription.objects.get(description_id=description_id)
            description_to_delete.delete()


def delete_image(all_actual_image_in_bd):
    for name in all_actual_image_in_bd:
        if str(name) != "":
            file_path = os.path.join(settings.MEDIA_ROOT, str(name))
            os.remove(str(file_path))