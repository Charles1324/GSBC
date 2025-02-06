from django.urls import path

from . import views

urlpatterns = [
    # SETTING
    path("", views.show_purchase_order_invoice, name='show_purchase_order_invoice'),

    path("orderdetailinvoice/<str:purchase_id>", views.show_order_detail_invoice, name='show_order_detail_invoice'),

    path("cancelorderinvoice/", views.show_cancel_order_invoice, name='show_cancel_order_invoice'),
    path("finishorderinvoice/", views.show_finish_order_invoice, name='show_finish_order_invoice'),
    path("allpurchaseorderinvoice/", views.show_all_order_invoice, name='show_all_order_invoice'),
    path("allbilledonly/", views.show_billed_only, name='show_billed_only_invoice'),

    path("wasbilled/<str:purchase_id>", views.was_billed, name='was_billed'),

    # SEARCH
    path("searchcustomerinvoice/", views.search_customer_invoice, name='search_customer_invoice'),
    path("searchinvoice/<str:customer>/", views.show_all_order_invoice, name='search_purchase_order_invoice'),
    path("searchcancelorderinvoice/<str:customer>", views.show_cancel_order_invoice, name='search_cancel_purchase_order_invoice'),
    path("searchfinishorderinvoice/<str:customer>", views.show_finish_order_invoice, name='search_finish_purchase_order_invoice'),
    path("searchbilledorderinvoice/<str:customer>", views.show_billed_only, name='search_all_billed_invoice'),
]