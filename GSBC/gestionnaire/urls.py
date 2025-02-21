from django.conf import settings
from django.conf.urls.static import static
from django.urls import path

from . import views

urlpatterns = [
    # LOGIN

    # HOME
    path("", views.show_all_personnal_purchase_order, name='home_all_personnal_purchase_order'),
    path("allpurchaseorder/", views.show_all_purchase_order, name='home_all_purchase_order'),
    path("newpurchaseorder/", views.new_purchase_order, name='new_purchase_order'),
    path("cancelorder/", views.show_all_cancel_purchase_order, name='home_all_cancel_purchase_order'),
    path("finishorder/", views.show_all_finish_purchase_order, name='home_all_finish_purchase_order'),

    # SEARCH
    path("searchcustomer/", views.search_customer, name='search_customer'),
    path("search/<str:customer>/", views.show_all_purchase_order, name='search_purchase_order'),
    path("searchcancelorder/<str:customer>", views.show_all_cancel_purchase_order, name='search_cancel_purchase_order'),
    path("searchfinishorder/<str:customer>", views.show_all_finish_purchase_order, name='search_finish_purchase_order'),

    # PURCHASE ORDER
    path("viewpurchaseorder/<str:purchase_id>", views.view_purchase_order, name='view_purchase_order'),
    path("viewpurchaseorder/<str:purchase_id>/<str:notif_id>", views.view_purchase_order, name='view_purchase_order_notif'),
    path("editpurchaseorder/<str:purchase_id>", views.edit_purchase_order, name='edit_purchase_order'),
    # path("cancelpurchaseorder/<str:purchase_id>", views.cancel_purchase_order, name='cancel_purchase_order'),
    path("verifieinfo/", views.verifie_purchase_order_info, name='verifie_purchase_order_info'),
    path("createpurchaseorder/", views.create_purchase_order, name='create_purchase_order'),
    path("deleteimage/<str:purchase_id>/<str:no_image>", views.delete_image_number, name='delete_image'),
    path("printpurchaseorder/<str:purchase_id>", views.print_purchase_order, name='print_purchase_order'),
    path("printpurchaseordervisuals/<str:purchase_id>", views.print_purchase_order_visuals, name='print_purchase_order_visuals'),

    # SOUMISSION
    path("soumission/", views.soumission, name='soumission'),

    # LOGIN
    path('accounts/login/', views.custom_login, name='login_page'),
    path('logout/', views.custom_logout, name='logout'),

    # AJAX
    path('cancelorderajax/', views.cancel_purchase_order_ajax, name='cancel_purchase_order_ajax'),
    path('deletenotification/', views.delete_notification_ajax, name='delete_notification_ajax'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)



# image = models.FileField(upload_to='images/', blank=True, null=True)