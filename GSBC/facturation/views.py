from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator

from .models import *

try:
    ORDER_CANCEL_FK = get_object_or_404(State, is_cancel_order=True).state_id
except:
    ORDER_CANCEL_FK = None
try:
    ORDER_FINISH_FK = get_object_or_404(State, is_finish_order=True).state_id
except:
    ORDER_FINISH_FK = None
PAGE_SIZE = 13

# Create your views here.
def show_purchase_order_invoice(request, customer=None):
    page_number = request.GET.get("page", 1)

    try:
        my_user = request.user
    except:
        my_user = "*** Error ***"
        messages.error(request, "Une erreur est survenur lors du chargement de cette page.")

    base_query = PurchaseOrder.objects.filter(state_fk=ORDER_FINISH_FK).exclude(is_invoice=True).order_by("-order_id") | PurchaseOrder.objects.filter(state_fk=ORDER_CANCEL_FK).exclude(is_invoice=True).order_by("-order_id")

    if customer != None:
        base_query = base_query.filter(customer__icontains=customer)

    if len(base_query) == 0:
        return redirect("show_all_order_invoice")

    paginator = Paginator(base_query, PAGE_SIZE)
    page_obj = paginator.get_page(page_number)

    data = {"my_user" : my_user, "page_obj" : page_obj, "customer" : customer}
    return render(request, "facturation/show_purchase_order_invoice.html", data)


def show_billed_only(request, customer=None):
    page_number = request.GET.get("page", 1)

    try:
        my_user = request.user
    except:
        my_user = "*** Error ***"
        messages.error(request, "Une erreur est survenur lors du chargement de cette page.")

    base_query = PurchaseOrder.objects.all().exclude(is_invoice=False).order_by("-order_id")

    if customer != None:
        base_query = base_query.filter(customer__icontains=customer)

    if len(base_query) == 0:
        return redirect("show_all_order_invoice")

    paginator = Paginator(base_query, PAGE_SIZE)
    page_obj = paginator.get_page(page_number)

    data = {"my_user" : my_user, "page_obj" : page_obj, "customer" : customer, "show_billed_only" : True}
    return render(request, "facturation/show_purchase_order_invoice.html", data)


@login_required
def search_customer_invoice(request):
    if request.method == "POST":
        customer = request.POST["customer"]
        state = request.POST["state"]

        if customer == "":
            return redirect("show_purchase_order_invoice")

        if customer != "" and state == "cancel":
            return redirect("search_cancel_purchase_order_invoice", customer)
        elif customer != "" and state == "finish":
            return redirect("search_finish_purchase_order_invoice", customer)
        elif customer != "" and state == "billed":
            return redirect("search_all_billed_invoice", customer)
        elif customer != "" and state == "":
            return redirect("search_purchase_order_invoice", customer)

    messages.error(request, "Une erreur est survenue!", {"my_user" : request.user})
    return redirect("show_purchase_order_invoice")


# This is for show all cancel purchase order.
# Take 1 argument (1- customer for search. this is not necessary)
@login_required
def show_cancel_order_invoice(request, customer=None):
    page_number = request.POST.get("page", 1)

    show_cancel_invoice = True
    show_finish_invoice = False

    base_query = PurchaseOrder.objects.filter(state_fk=ORDER_CANCEL_FK).order_by("order_id")

    if customer != None:
        base_query = base_query.filter(customer__icontains=customer)

    paginator = Paginator(base_query, PAGE_SIZE)
    page_obj = paginator.get_page(page_number)

    data = {"my_user" : request.user, "page_obj" : page_obj, "show_cancel_invoice" : show_cancel_invoice, "show_finish_invoice" : show_finish_invoice}

    return render(request, "facturation/show_purchase_order_invoice.html", data)


# This is for show all cancel purchase order.
# Take 1 argument (1- customer for search. this is not necessary)
@login_required
def show_finish_order_invoice(request, customer=None):
    page_number = request.POST.get("page", 1)

    show_cancel_invoice = False
    show_finish_invoice = True

    base_query = PurchaseOrder.objects.filter(state_fk=ORDER_FINISH_FK).order_by("order_id")

    if customer != None:
        base_query = base_query.filter(customer__icontains=customer)

    paginator = Paginator(base_query, PAGE_SIZE)
    page_obj = paginator.get_page(page_number)

    data = {"my_user" : request.user, "page_obj" : page_obj, "show_cancel_invoice" : show_cancel_invoice, "show_finish_invoice" : show_finish_invoice}

    return render(request, "facturation/show_purchase_order_invoice.html", data)


def show_all_order_invoice(request, customer=None):
    page_number = request.GET.get("page", 1)

    try:
        my_user = request.user
    except:
        my_user = "*** Error ***"
        messages.error(request, "Une erreur est survenur lors du chargement de cette page.")

    base_query = PurchaseOrder.objects.filter(state_fk=ORDER_FINISH_FK).order_by("-order_id") | PurchaseOrder.objects.filter(state_fk=ORDER_CANCEL_FK).order_by("-order_id")

    if customer != None:
        base_query = base_query.filter(customer__icontains=customer)


    paginator = Paginator(base_query, PAGE_SIZE)
    page_obj = paginator.get_page(page_number)

    data = {"my_user" : my_user, "page_obj" : page_obj, "customer" : customer, "show_all_invoice" : True}
    return render(request, "facturation/show_purchase_order_invoice.html", data)


def was_billed(request, purchase_id):
    try:
        order = get_object_or_404(PurchaseOrder, order_id=purchase_id)

        if order.is_invoice:
            order.is_invoice = False
        else:
            order.is_invoice = True
        order.save()

        messages.success(request, "Modification effectuée avec succès.")
    except:
        messages.error(request, "Une erreur est survenue lors de la facturation de cette commande.")
    finally:
        return redirect("show_purchase_order_invoice")
    

def show_order_detail_invoice(request, purchase_id):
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
    
    return render(request, "facturation/orderdetail.html", data) 