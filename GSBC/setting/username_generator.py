from .models import AuthUser
import random

def username_generator(first_name, last_name, actual_username=None):

    first_name = first_name.lower().strip()
    last_name = last_name.lower().strip()

    username = f"{first_name}.{last_name}"

    if actual_username != None:
        if first_name in actual_username and last_name in actual_username:
            return actual_username

    username_already_existe = verifie_username_already_existe(username)
    if username_already_existe:
        username = f"{first_name}.{last_name}{random.randrange(1, 999)}"
        username_already_existe = verifie_username_already_existe(username)
        if username_already_existe:
            return f"{first_name}.{last_name}{random.randrange(1, 999)}{random.randrange(1, 99)}"
        else:
            return username
    else:
        return username



def verifie_username_already_existe(username):
    all_user = AuthUser.objects.all()

    for user in all_user:
        user_username = user.username
        if user_username.lower().strip() == username.lower().strip():
            return True
        
    return False