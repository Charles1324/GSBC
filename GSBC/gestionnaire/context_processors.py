from .models import Notifications

def get_all_notifications(request):
    try:
        my_user = request.user

        notifications = Notifications.objects.filter(user_fk=my_user.id).order_by("-notif_id")
        notif_not_read_count = 0
        for notif in notifications:
            if notif.is_read == 0:
                notif_not_read_count += 1
    except:
        return {}

    return {"notifications" : notifications, "notif_not_read_count" : notif_not_read_count}


def get_my_user(request):
    try:
        return {"my_user" : request.user}
    except:
        return {"my_user" : "** ERROR **"}