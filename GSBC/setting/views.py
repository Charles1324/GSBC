from django.shortcuts import redirect, render
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.admin.views.decorators import user_passes_test

from .username_generator import username_generator
from gestionnaire.functions.others import verifie_prices

from .models import *
from django.utils import timezone


def is_superuser(user):
    return user.is_superuser

superuser_required = user_passes_test(is_superuser, login_url='/', redirect_field_name=None)


# Create your views here.
@superuser_required
def show_setting(request):
    my_user = request.user
    return render(request, "setting/setting.html", {"my_user" : my_user})


@superuser_required
def states_settings(request):
    data = {"my_user" : request.user, "states" : State.objects.filter(is_active=1)}
    return render(request, "setting/states_settings.html", data)


@superuser_required
def edit_state(request, state_id):
    data = {"my_user" : request.user, "state" : State.objects.get(state_id=state_id), "method" : "edit"}
    return render(request, "setting/edit_state.html", data)


@superuser_required
def update_state(request):
    if request.POST:
        state_id = request.POST["id"]

        if state_id == "":
            messages.error(request, "Une erreur est survenue (ID de l'état manquant).")
            return redirect("states_settings")
        else:
            state = State.objects.get(state_id=state_id)

        name = request.POST["name"]

        state.name = name

        state.save()
        messages.success(request, "Modifications enregistrer avec succès.")

    return redirect("states_settings")


@superuser_required
def create_state(request):
    if request.POST:
        State.objects.create(name = request.POST["name"], is_active = True)
        return redirect("states_settings")

    return render(request, "setting/edit_state.html", {"my_user" : request.user, "method" : "create"})


@superuser_required
def delete_state(request, state_id):
    try:
        state = State.objects.get(state_id=state_id)
        state.is_active = False
        state.save()
        messages.success(request, "État supprimer avec succès.")
    except:
        messages.error(request, "Une erreur est survenue lors de la suppression de l'état.")

    return redirect("states_settings")


@superuser_required
def supports_settings(request):
    data = {"my_user" : request.user, "supports" : Supports.objects.filter(is_active=1)}
    return render(request, "setting/supports_settings.html", data)


@superuser_required
def edit_support(request, support_id):
    data = {"my_user" : request.user, "support" : Supports.objects.get(support_id=support_id), "method" : "edit"}
    return render(request, "setting/edit_support.html", data)


@superuser_required
def update_support(request):
    if request.POST:
        support_id = request.POST["id"]

        if support_id == "":
            messages.error(request, "Une erreur est survenue (ID du support manquant).")
            return redirect("supports_settings")
        else:
            support = Supports.objects.get(support_id=support_id)

        name = request.POST["name"]
        size = request.POST["size"]
        price_one = request.POST["price_one"]
        price_two = request.POST["price_two"]
        price_three = request.POST["price_three"]

        support.name = name
        support.size = size
        support.price_one = price_one
        support.price_two = price_two
        support.price_three = price_three

        support.save()
        messages.success(request, "Modifications enregistrer avec succès.")

    return redirect("supports_settings")


@superuser_required
def create_support(request):
    if request.POST:
        Supports.objects.create(
            name = request.POST["name"],
            size = request.POST["size"],
            price_one = verifie_prices(request.POST["price_one"]),
            price_two = verifie_prices(request.POST["price_two"]),
            price_three = verifie_prices(request.POST["price_three"]),
            is_active = True
        )
        return redirect("supports_settings")

    return render(request, "setting/edit_support.html", {"my_user" : request.user, "method" : "create"})


@superuser_required
def delete_support(request, support_id):
    try:
        support = Supports.objects.get(support_id=support_id)
        support.is_active = False
        support.save()
        messages.success(request, "Support supprimer avec succès.")
    except:
        messages.error(request, "Une erreur est survenue lors de la suppression du support.")

    return redirect("supports_settings")



@superuser_required
def laminated_settings(request):
    data = {"my_user" : request.user, "laminated" : Laminated.objects.filter(is_active=1)}
    return render(request, "setting/laminated_settings.html", data)


@superuser_required
def edit_laminate(request, laminated_id):
    data = {"my_user" : request.user, "laminate" : Laminated.objects.get(laminated_id=laminated_id), "method" : "edit"}
    return render(request, "setting/edit_laminate.html", data)


@superuser_required
def update_laminate(request):
    if request.POST:
        laminated_id = request.POST["id"]

        if laminated_id == "":
            messages.error(request, "Une erreur est survenue (ID du laminé manquant).")
            return redirect("laminated_settings")
        else:
            laminate = Laminated.objects.get(laminated_id=laminated_id)

        name = request.POST["name"]

        laminate.name = name

        laminate.save()
        messages.success(request, "Modifications enregistrer avec succès.")

    return redirect("laminated_settings")


@superuser_required
def create_laminate(request):
    if request.POST:
        Laminated.objects.create(
            name = request.POST["name"],
            is_active = True
        )
        return redirect("laminated_settings")

    return render(request, "setting/edit_laminate.html", {"my_user" : request.user, "method" : "create"})


@superuser_required
def delete_laminate(request, laminated_id):
    try:
        laminate = Laminated.objects.get(laminated_id=laminated_id)
        laminate.is_active = False
        laminate.save()
        messages.success(request, "Laminé supprimer avec succès.")
    except:
        messages.error(request, "Une erreur est survenue lors de la suppression du laminé.")

    return redirect("laminated_settings")



@superuser_required
def materials_settings(request):
    data = {"my_user" : request.user, "materials" : Material.objects.filter(is_active=1)}
    return render(request, "setting/materials_settings.html", data)


@superuser_required
def edit_material(request, material_id):
    data = {"my_user" : request.user, "material" : Material.objects.get(material_id=material_id), "method" : "edit"}
    return render(request, "setting/edit_material.html", data)


@superuser_required
def update_material(request):
    if request.POST:
        material_id = request.POST["id"]

        if material_id == "":
            messages.error(request, "Une erreur est survenue (ID du matériel manquant).")
            return redirect("materials_settings")
        else:
            material = Material.objects.get(material_id=material_id)

        name = request.POST["name"]

        material.name = name

        material.save()
        messages.success(request, "Modifications enregistrer avec succès.")

    return redirect("materials_settings")


@superuser_required
def create_material(request):
    if request.POST:
        Material.objects.create(
            name = request.POST["name"],
            is_active = True
        )
        return redirect("materials_settings")

    return render(request, "setting/edit_material.html", {"my_user" : request.user, "method" : "create"})


@superuser_required
def delete_material(request, material_id):
    try:
        material = Material.objects.get(material_id=material_id)
        material.is_active = False
        material.save()
        messages.success(request, "Matériel supprimer avec succès.")
    except:
        messages.error(request, "Une erreur est survenue lors de la suppression du matériel.")

    return redirect("materials_settings")



@superuser_required
def preparations_settings(request):
    data = {"my_user" : request.user, "preparations" : Preparation.objects.filter(is_active=1)}
    return render(request, "setting/preparations_settings.html", data)


@superuser_required
def edit_preparation(request, preparation_id):
    data = {"my_user" : request.user, "preparation" : Preparation.objects.get(prepare_id=preparation_id), "method" : "edit"}
    return render(request, "setting/edit_preparation.html", data)


@superuser_required
def update_preparation(request):
    if request.POST:
        preparation_id = request.POST["id"]

        if preparation_id == "":
            messages.error(request, "Une erreur est survenue (ID de la méthode de préparation manquant).")
            return redirect("preparations_settings")
        else:
            preparation = Preparation.objects.get(prepare_id=preparation_id)

        name = request.POST["name"]

        preparation.name = name

        preparation.save()
        messages.success(request, "Modifications enregistrer avec succès.")

    return redirect("preparations_settings")


@superuser_required
def create_preparation(request):
    if request.POST:
        Preparation.objects.create(
            name = request.POST["name"],
            is_active = True
        )
        return redirect("preparations_settings")

    return render(request, "setting/edit_preparation.html", {"my_user" : request.user, "method" : "create"})


@superuser_required
def delete_preparation(request, preparation_id):
    try:
        preparation = Preparation.objects.get(prepare_id=preparation_id)
        preparation.is_active = False
        preparation.save()
        messages.success(request, "Méthode de préparation supprimer avec succès.")
    except:
        messages.error(request, "Une erreur est survenue lors de la suppression de la méthode de préparation.")

    return redirect("preparations_settings")


@superuser_required
def users_settings(request):
    data = {"my_user" : request.user, "users" : AuthUser.objects.filter(is_active=True)}
    return render(request, "setting/users_settings.html", data)


@superuser_required
def edit_user(request, user_id):
    data = {"my_user" : request.user, "n_user" : AuthUser.objects.get(id=user_id), "method" : "edit"}
    return render(request, "setting/edit_user.html", data)


@superuser_required
def update_user(request):
    if request.POST:
        user_id = request.POST["id"]

        if user_id == "":
            messages.error(request, "Une erreur est survenue (ID de l'utilisateur manquant).")
            return redirect("users_settings")
        else:
            user = User.objects.get(id=user_id)

        first_name = request.POST["first_name"]
        last_name = request.POST["last_name"]

        try:
            if request.POST["is_superuser"]:
                is_superuser = True
        except:
            is_superuser = False

        try:
            password = request.POST["password"]
            confirm_password = request.POST["confirm_password"]
        except:
            password = ""
            confirm_password = ""

        if password != confirm_password:
            messages.error(request, "Les mots de passe ne correspond pas!")
            return redirect("users_settings")

        username = username_generator(first_name, last_name, user.username)

        user.first_name = first_name
        user.last_name = last_name
        user.username = username

        if password != "" and confirm_password != "":
            user.set_password(password)

        user.is_superuser = is_superuser

        user.save()

        messages.success(request, "Modifications enregistrer avec succès.")

    return redirect("users_settings")


@superuser_required
def create_user(request):
    if request.POST:
        try:
            if request.POST["is_superuser"]:
                is_superuser = True
        except:
            is_superuser = False

        password = request.POST["password"]
        confirm_password = request.POST["confirm_password"]

        if password != confirm_password:
            messages.error(request, "Les mots de passe ne correspond pas!")
            return redirect("users_settings")

        username = username_generator(request.POST["first_name"], request.POST["last_name"])

        User.objects.create_user(
            password = password,
            is_superuser = is_superuser,
            username = username,
            first_name = request.POST["first_name"],
            last_name = request.POST["last_name"],
            email = "designjonquiere@gmail.com",
            is_staff = True,
            is_active = True,
            date_joined = timezone.now(),
        )
        return redirect("users_settings")

    return render(request, "setting/edit_user.html", {"my_user" : request.user, "method" : "create"})


@superuser_required
def delete_user(request, user_id):
    try:
        user = AuthUser.objects.get(id=user_id)
        user.is_active = False
        user.save()
        messages.success(request, "L'utilisateur a été supprimer avec succès.")
    except:
        messages.error(request, "Une erreur est survenue lors de la suppression de la méthode de préparation.")

    return redirect("users_settings")