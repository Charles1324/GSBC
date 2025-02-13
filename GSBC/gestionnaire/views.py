from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.core.paginator import Paginator
from django.db.models import Q
from django.http import JsonResponse
from django.conf import settings


from .models import *

from gestionnaire.functions.update import update_purchase_order
from gestionnaire.functions.create import create_purchase_order
from gestionnaire.functions.others import calcul_total

from datetime import datetime
from random import random
from functools import reduce
import os

try:
    ORDER_CANCEL_FK = get_object_or_404(State, is_cancel_order=True).state_id
except:
    ORDER_CANCEL_FK = None
try:
    ORDER_FINISH_FK = get_object_or_404(State, is_finish_order=True).state_id
except:
    ORDER_FINISH_FK = None
    
PAGE_SIZE = 13


def bulk_creat_order(num_bulk=10):
    customers = [
        "Charles",
        "McDo",
        "IGA",
        "PSC",
        "ROUGE",
        "MTG Crawler"
    ]
    for i in range(num_bulk):
        purchase_order = PurchaseOrder.objects.create(
            state_fk = State.objects.get(state_id=4),
            order_date = datetime.today().date(),
            impression = datetime.today().date(),
            kind_fk = Kind.objects.get(kind_id=1),
            appointment_date = datetime.today().date(),
            delivery_date = datetime.today().date(),
            customer = customers[int(random() * 6)],
            phone = "5145555555",
            info_by_fk = AuthUser.objects.get(id=1),
            all_verification = False,
            is_invoice = False,
        )
        FinalVerifications.objects.create(
            order_fk = purchase_order.order_id,
            check_dimensions = True,
            check_annoying_elements = True,
            customer_approval = True,
            overlap = True,
            bleed = True,
            quality_picture_and_logo = True,
            name_tiles = True,
            good_material = True,
            test_print = True,
            detailed_plan = True,
            clear_purchase_order = True,
            backup_in_right_place = True,
        )
        i+=1

        if i == num_bulk:
            break


# This view is for show all assign purchase order
@login_required
def show_all_personnal_purchase_order(request, customer=None):
    page_number = request.GET.get("page", 1)

    try:
        my_user = request.user
    except:
        my_user = "*** Error ***"
        messages.error(request, "Une erreur est survenur lors du chargement de cette page.")

    base_query = PurchaseOrder.objects.all().exclude(state_fk=ORDER_CANCEL_FK).exclude(state_fk=ORDER_FINISH_FK).order_by("-order_id").filter(made_by_fk=my_user.id)

    if customer != None:
        base_query = base_query.filter(customer__icontains=customer)

    if len(base_query) == 0:
        return redirect("home_all_purchase_order")

    paginator = Paginator(base_query, PAGE_SIZE)
    page_obj = paginator.get_page(page_number)

    data = {"my_user" : my_user, "page_obj" : page_obj, "customer" : customer}
    return render(request, "gestionnaire/index.html", data)


# This view show all purchase order. (Show a basic information about a purchase order)
@login_required
def show_all_purchase_order(request, customer=None):
    page_number = request.GET.get("page", 1)

    base_query = PurchaseOrder.objects.all().exclude(state_fk=ORDER_CANCEL_FK).exclude(state_fk=ORDER_FINISH_FK).order_by("-order_id")

    if customer != None:
        base_query = base_query.filter(customer__icontains=customer)

    paginator = Paginator(base_query, PAGE_SIZE)
    page_obj = paginator.get_page(page_number)

    data = {"my_user" : request.user, "page_obj" : page_obj, "customer" : customer, "show_all_order" : True}
    return render(request, "gestionnaire/index.html", data)


# This view is use for search a purchase order with a customer.
@login_required
def search_customer(request):
    if request.method == "POST":
        customer = request.POST["customer"]
        state = request.POST["state"]

        if customer == "":
            return redirect("home_all_purchase_order")

        if customer != "" and state == "cancel":
            return redirect("search_cancel_purchase_order", customer)
        elif customer != "" and state == "finish":
            return redirect("search_finish_purchase_order", customer)
        elif customer != "" and state == "":
            return redirect("search_purchase_order", customer)

    messages.error(request, "Une erreur est survenue!", {"my_user" : request.user})
    return redirect("home_all_purchase_order")


# This is for show all cancel purchase order.
# Take 1 argument (1- customer for search. this is not necessary)
@login_required
def show_all_cancel_purchase_order(request, customer=None):
    page_number = request.POST.get("page", 1)

    show_cancel_order = True
    show_finish_order = False

    base_query = PurchaseOrder.objects.filter(state_fk=ORDER_CANCEL_FK).order_by("order_id")

    if customer != None:
        base_query = base_query.filter(customer__icontains=customer)

    paginator = Paginator(base_query, PAGE_SIZE)
    page_obj = paginator.get_page(page_number)

    data = {"my_user" : request.user, "page_obj" : page_obj, "show_cancel_order" : show_cancel_order, "show_finish_order" : show_finish_order}

    return render(request, "gestionnaire/index.html", data)


# This is for show all cancel purchase order.
# Take 1 argument (1- customer for search. this is not necessary)
@login_required
def show_all_finish_purchase_order(request, customer=None):
    page_number = request.POST.get("page", 1)

    show_cancel_order = False
    show_finish_order = True

    base_query = PurchaseOrder.objects.filter(state_fk=ORDER_FINISH_FK).order_by("order_id")

    if customer != None:
        base_query = base_query.filter(customer__icontains=customer)

    paginator = Paginator(base_query, PAGE_SIZE)
    page_obj = paginator.get_page(page_number)

    data = {"my_user" : request.user, "page_obj" : page_obj, "show_cancel_order" : show_cancel_order, "show_finish_order" : show_finish_order}

    return render(request, "gestionnaire/index.html", data)


# This view is use for watch a detail about a purchase order.
# Take 1 argument (1- purchase order id).
@login_required
def view_purchase_order(request, purchase_id):
    purchase_order = PurchaseOrder.objects.get(order_id=purchase_id)

    data = {
            "my_user" : request.user,
            "purchase_order" : purchase_order,
            "method" : "view",
            "states" : State.objects.all(),
            "reception" : str(purchase_order.order_date),
            "impression" : str(purchase_order.impression),
            "appointment_date" : str(purchase_order.appointment_date),
            "delivery_date" : str(purchase_order.delivery_date),
            "advised_date" : str(purchase_order.advised_date),
            "all_user" : AuthUser.objects.all(),
            "supports" : Supports.objects.all(),
            "preparations" : Preparation.objects.all(),
            "materials" : Material.objects.all(),
            "laminates" : Laminated.objects.all(),
            "descriptions" : OrderDescription.objects.filter(order_fk=purchase_id),
            "all_verification" : FinalVerifications.objects.get(order_fk=purchase_id),
        }


    return render(request, "gestionnaire/purchaseorderform.html", data)


def query_edit(purchase_order):
    query = [Q(is_active=True)]
    if purchase_order.info_by_fk:
        query.append(Q(id=purchase_order.info_by_fk.id))

    if purchase_order.made_by_fk:
        query.append(Q(id=purchase_order.made_by_fk.id))

    if purchase_order.prepare_by_fk:
        query.append(Q(id=purchase_order.prepare_by_fk.id))

    if purchase_order.advised_by_fk:
        query.append(Q(id=purchase_order.advised_by_fk.id))

    query = reduce(lambda x, y: x | y, query)

    return query

# This view is for update a purchase order.
# Take 1 argument (1- purchase order id).
@login_required
def edit_purchase_order(request, purchase_id):
    purchase_order = PurchaseOrder.objects.get(order_id=purchase_id)

    query = query_edit(purchase_order)

    data = {
            "my_user" : request.user,
            "purchase_order" : purchase_order,
            "method" : "edit",
            "states" : State.objects.filter(is_active=True),
            "reception" : str(purchase_order.order_date),
            "impression" : str(purchase_order.impression),
            "appointment_date" : str(purchase_order.appointment_date),
            "delivery_date" : str(purchase_order.delivery_date),
            "advised_date" : str(purchase_order.advised_date),
            "all_user" : AuthUser.objects.filter(query),
            "supports" : Supports.objects.filter(is_active=True),
            "preparations" : Preparation.objects.filter(is_active=True),
            "materials" : Material.objects.filter(is_active=True),
            "laminates" : Laminated.objects.filter(is_active=True),
            "descriptions" : OrderDescription.objects.filter(order_fk=purchase_id),
            "all_verification" : FinalVerifications.objects.get(order_fk=purchase_id),
        }

    return render(request, "gestionnaire/purchaseorderform.html", data)


# This view is use for delete a image in a purchase order.
# Take 2 arguments (1- purchase order id, 2- image number (one, two or three))
@login_required
def delete_image_number(request, purchase_id, no_image):
    purchase_order = PurchaseOrder.objects.get(order_id=purchase_id)
    image_name = ""
    if no_image == "one":
        image_name = str(purchase_order.image_one)
        purchase_order.image_one = None
    elif no_image == "two":
        image_name = str(purchase_order.image_two)
        purchase_order.image_two = None
    elif no_image == "three":
        image_name = str(purchase_order.image_three)
        purchase_order.image_three = None

    purchase_order.save()

    try:
        file_path = os.path.join(settings.MEDIA_ROOT, image_name)
        os.remove(str(file_path))
    except:
        messages.error(request, "Une erreur est survenur lors de la tentative de suppression.")

    return redirect("edit_purchase_order", purchase_id)


# This view return the default informations for a new purchase order form.
@login_required
def new_purchase_order(request):
    data = {
        "my_user" : request.user,
        "method" : "create",
        "states" : State.objects.filter(is_active=True),
        "reception" : str(datetime.today().date()),
        "supports" : Supports.objects.filter(is_active=True),
        "laminates" : Laminated.objects.filter(is_active=True),
        "materials" : Material.objects.filter(is_active=True),
        "preparations" : Preparation.objects.filter(is_active=True),
        "all_user" : AuthUser.objects.filter(is_active=True),
        }

    return render(request, "gestionnaire/purchaseorderform.html", data)


# This view verify if the purchase order is valide and return a error if a information is missing.
@login_required
def verifie_purchase_order_info(request):
    if request.method == "POST":
        def get_info(table, id):
            if id == "0":
                return None
            else:
                return get_object_or_404(table, **{table._meta.pk.name: id})

        def get_user(user_id):
            if user_id == "0":
                return None
            else:
                return get_object_or_404(AuthUser, id=user_id)

        images = ""
        if request.FILES:
            image_one = request.FILES.get("image_one", "")
            image_two = request.FILES.get("image_two", "")
            image_three = request.FILES.get("image_three", "")
            images = [
                image_one,
                image_two,
                image_three,
            ]

        all_check_verifications = {
            "check_dimensions" : False,
            "check_annoying_elements" : False,
            "customer_approval" : False,
            "overlap" : False,
            "bleed" : False,
            "quality_picture_and_logo" : False,
            "name_tiles" : False,
            "good_material" : False,
            "test_print" : False,
            "detailed_plan" : False,
            "clear_purchase_order" : False,
            "backup_in_right_place" : False,
            }


        for verification in all_check_verifications.keys():
            try:
                if request.POST.get(verification):
                    all_check_verifications[verification] = True
            except:
                all_check_verifications[verification] = False

        # Description
        descriptions_id = request.POST.getlist('id[]')
        quantities = request.POST.getlist('quantity[]')
        unit_prices = request.POST.getlist('unit_price[]')
        subtotals = request.POST.getlist('subtotal[]')
        descriptions = request.POST.getlist('description[]')
        supports = request.POST.getlist('support[]')
        other_supports = request.POST.getlist('other_support[]')
        laminates = request.POST.getlist("laminate[]")
        materials = request.POST.getlist("material[]")
        preparations = request.POST.getlist("preparation[]")

        # Purchase Order
        purchase_order_id = request.POST["purchase_order_id"]
        state = get_info(State, id=request.POST["states"])
        reception_date = request.POST.get("reception", "")
        impression = request.POST["impression"]
        try:
            kind = request.POST["kind"]
        except:
            kind = "delivery"
        appointment_date = request.POST["appointment_date"]
        delivery_date = request.POST["delivery_date"]
        customer = request.POST["customer"]
        responsible = request.POST["responsible"]
        email = request.POST["email"]
        phone = request.POST["phone"]
        order_number = request.POST["order_number"]
        no_stock = request.POST["no_stock"]
        specification = request.POST["specification"]
        info_by = get_user(request.POST["information_by"])
        made_by = get_user(request.POST["made_by"])
        prepare_by = get_user(request.POST["prepare_by"])
        advised_by = get_user(request.POST["advised_by"])
        advised_date = request.POST["advised_date"]
        deposit = request.POST["deposit"]
        invoice_number = request.POST["invoice_number"]
        total = calcul_total(subtotals)
        all_descriptions = []

        i = 0
        for descrip in descriptions:
            try:
                id = descriptions_id[i]
            except IndexError:
                id = 0

            all_descriptions.append(
                {
                    "description_id" : id,
                    "quantity" : quantities[i],
                    "unit_price" : unit_prices[i],
                    "subtotal" : subtotals[i],
                    "description" : descrip,
                    "support_use_fk" : get_info(Supports, supports[i]),
                    "other_support_use_fk" : get_info(Supports, other_supports[i]),
                    "materiel_fk" : get_info(Material, materials[i]),
                    "laminated_fk" : get_info(Laminated, laminates[i]),
                    "preparation_fk" : get_info(Preparation, preparations[i]),
                })

            i += 1

        purchase_order = {
            "order_id" : purchase_order_id,
            "state_fk" : state,
            "kind" : kind,
            "appointment_date" : appointment_date,
            "delivery_date" : delivery_date,
            "customer" : customer,
            "responsible" : responsible,
            "email" : email,
            "phone" : phone,
            "order_number" : order_number,
            "no_stock" : no_stock,
            "specification" : specification,
            "info_by" : info_by,
            "made_by" : made_by,
            "prepare_by" : prepare_by,
            "advised_by" : advised_by,
            "advised_date" : advised_date,
            "deposit" : deposit,
            "invoice_number" : invoice_number,
            "total" : total,
        }

        data = {
            "my_user" : request.user,
            "purchase_order" : purchase_order,
            "purchase_order_id" : purchase_order_id,
            "reception" : reception_date,
            "appointment_date" : appointment_date,
            "delivery_date" : delivery_date,
            "impression" : impression,
            "states" : State.objects.all,
            "supports" : Supports.objects.all,
            "laminates" : Laminated.objects.all,
            "materials" : Material.objects.all,
            "preparations" : Preparation.objects.all,
            "all_user" : AuthUser.objects.all,
            "all_verification" : True if state.state_id == 9 else False,
            "all_checked_verifications" : all_check_verifications,
            "images" : images,
            "descriptions" : all_descriptions
        }

        if kind == "appointment" and appointment_date == "":
            messages.error(request, "Veuillez entrer une date pour le rendez-vous.")
            return render(request, "gestionnaire/purchaseorderform.html", data)
        elif kind == "delivery" and delivery_date == "":
            messages.error(request, "Veuillez entrer une date de livraison.")
            return render(request, "gestionnaire/purchaseorderform.html", data)
        elif all_descriptions == []:
            messages.error(request, "Vous devez ajouter au moin une description à la commande.")
            return render(request, "gestionnaire/purchaseorderform.html", data)

        descriptions_id = [x for x in descriptions_id if x != "0"]

        if descriptions_id == []:
            create_purchase_order(data)
            messages.success(request, "Bon de commande créer avec succès.")
        else:
            update_purchase_order(data, purchase_order_id)
            messages.success(request, "Le bon de commande a été mise à jour avec succès.")

    return redirect("home_all_personnal_purchase_order")


# This view is use for cancel a purchase order.
# Take 1 argument (1- purchase order id).
# @login_required
# def cancel_purchase_order(request, purchase_id):
#     purchase_order = PurchaseOrder.objects.get(order_id=purchase_id)
#     if ORDER_CANCEL_FK != None:
#         purchase_order.state_fk = State.objects.get(state_id=ORDER_CANCEL_FK)
#     else:
#         purchase_order.state_fk = State.objects.get(state_id=State.objects.filter(is_cancel_order=True).first().state_id)
#     purchase_order.save()

#     return redirect("home_all_personnal_purchase_order")


# This view is use for cancel a purchase order.
# Return a JsonResponse with all purchase order updated.
@login_required
def cancel_purchase_order_ajax(request):
    # bulk_creat_order(20)
    if request.method == "POST":
        purchase_id = request.POST.get("purchase_id")
        reason = request.POST.get("reason")
        show_all_order = request.POST.get("show_all_order")

        page_number = request.POST.get("current_page")

        try:
            purchase_order = PurchaseOrder.objects.get(order_id=purchase_id)
        except:
            messages.error(request, "Une erreur est survenue lors de la tentative d'annulation de la commande.")
            return redirect("home_all_personnal_purchase_order")
        
        try:
            order_cancel_fk = State.objects.get(state_id=State.objects.filter(is_cancel_order=True).first().state_id)
            order_finish_fk = State.objects.get(state_id=State.objects.filter(is_finish_order=True).first().state_id)
        except:
            print("------------------------------------------------------------------------")
            print("ERROR :: cancel_purchase_order_ajax - order_cancel_fk or order_finish_fk")
            print("------------------------------------------------------------------------")
        
        try:
            purchase_order.state_fk = order_cancel_fk
            purchase_order.cancel_reason = reason
            purchase_order.save()
        except:
            print("---------------------------------")
            print("ERROR :: cancel_purchase_order_ajax - Impossible d'enregistrer la modification")
            print("---------------------------------")

        try:
            my_user = request.user
        except:
            my_user = "*** Error ***"
            messages.error(request, "Une erreur est survenur lors du chargement de cette page.")

        if show_all_order:
            base_query = PurchaseOrder.objects.all().exclude(state_fk=order_cancel_fk).exclude(state_fk=order_finish_fk).order_by("-order_id")
        else:
            base_query = PurchaseOrder.objects.all().exclude(state_fk=order_cancel_fk).exclude(state_fk=order_finish_fk).order_by("-order_id").filter(made_by_fk=my_user.id)
        
        paginator = Paginator(base_query, PAGE_SIZE)
        page_obj = paginator.get_page(page_number)

        orders_data = []
        for order in page_obj:
            try:
                made_by = f"{order.made_by_fk.first_name} {order.made_by_fk.last_name}" if order.made_by_fk else ""
            except:
                made_by = ""
                
            orders_data.append({
                "order_id" : order.order_id,
                "customer" : order.customer,
                "responsible" : order.responsible if order.responsible else "",
                "made_by" : made_by,
                "state" : order.state_fk.name,
                "kind" : order.kind_fk.name,
                "delivery_date" : order.delivery_date if order.kind_fk.name != "appointment" else order.appointment_date,
                "order_date" : order.order_date,
            })

    return JsonResponse({
        "orders" : orders_data,
        "has_previous" : page_obj.has_previous(),
        "has_next" : page_obj.has_next(),
        'current_page': page_obj.number,
        "total_pages" : page_obj.paginator.num_pages,     
    })


# This view is use for print a purchase order.
# Take 1 argument (1- purchase order id).
@login_required
def print_purchase_order(request, purchase_id):
    purchase_order = PurchaseOrder.objects.get(order_id=purchase_id)

    data = {
            "my_user" : request.user,
            "purchase_order" : purchase_order,
            "method" : "view",
            "states" : State.objects.all(),
            "reception" : str(purchase_order.order_date),
            "impression" : str(purchase_order.impression),
            "appointment_date" : str(purchase_order.appointment_date),
            "delivery_date" : str(purchase_order.delivery_date),
            "advised_date" : str(purchase_order.advised_date),
            "all_user" : AuthUser.objects.all(),
            "supports" : Supports.objects.all(),
            "preparations" : Preparation.objects.all(),
            "materials" : Material.objects.all(),
            "laminates" : Laminated.objects.all(),
            "descriptions" : OrderDescription.objects.filter(order_fk=purchase_id)
        }

    return render(request, "gestionnaire/print_purchase_order.html", data)


# This view is use for print a purchase order visual.
# Take 1 argument (1- purchase order id).
@login_required
def print_purchase_order_visuals(request, purchase_id):
    purchase_order = PurchaseOrder.objects.get(order_id=purchase_id)

    data = {
        "my_user" : request.user,
        "purchase_order" : purchase_order,
    }

    return render(request, "gestionnaire/print_purchase_order_visuals.html", data)


# This view is use for soumission.
@login_required
def soumission(request):
    data = {
        "supports" : Supports.objects.all(),
        "laminates" : Laminated.objects.all(),
        "materials" : Material.objects.all(),
    }

    return render(request, "gestionnaire/soumission.html", data)


# SECTION LOGIN/LOGOUT
# This view is use for login.
def custom_login(request):
    if request.user.is_authenticated and request.user.is_staff:
        return redirect('home_all_personnal_purchase_order')

    error_message = None
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None and user.is_staff:
            login(request, user)
            return redirect('home_all_personnal_purchase_order')
        elif user is not None and user.is_staff is not True:
            error_message = "Accès non-autorisé"
        else:
            error_message = "Nom d'utilisateur ou mot de passe invalide"

    return render(request, 'registration/login.html', {"my_user" : request.user, 'error_message': error_message})


# This view is use for logout.
def custom_logout(request):
    logout(request)
    return redirect('login_page')