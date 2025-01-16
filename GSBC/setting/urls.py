from django.urls import path

from . import views

urlpatterns = [
    # SETTING
    path("", views.show_setting, name='show_setting'),

    # STATES
    path("states/", views.states_settings, name='states_settings'),
    path("states/editstate/<str:state_id>", views.edit_state, name='edit_state'),
    path("states/deletestate/<str:state_id>", views.delete_state, name='delete_state'),
    path("states/updatestate", views.update_state, name='update_state'),
    path("states/createstate/", views.create_state, name='create_state'),

    # SUPPORTS
    path("supports/", views.supports_settings, name='supports_settings'),
    path("supports/editsupport/<str:support_id>", views.edit_support, name='edit_support'),
    path("supports/deletesupport/<str:support_id>", views.delete_support, name='delete_support'),
    path("supports/updatesupport", views.update_support, name='update_support'),
    path("supports/createsupport/", views.create_support, name='create_support'),

    # LAMINATED
    path("laminated/", views.laminated_settings, name='laminated_settings'),
    path("laminated/editlaminate/<str:laminated_id>", views.edit_laminate, name='edit_laminate'),
    path("laminated/deletelaminate/<str:laminated_id>", views.delete_laminate, name='delete_laminate'),
    path("laminated/updatelaminate", views.update_laminate, name='update_laminate'),
    path("laminated/createlaminate/", views.create_laminate, name='create_laminate'),

    # MATERIALS
    path("materials/", views.materials_settings, name='materials_settings'),
    path("materials/editmaterial/<str:material_id>", views.edit_material, name='edit_material'),
    path("materials/deletematerial/<str:material_id>", views.delete_material, name='delete_material'),
    path("materials/updatematerial", views.update_material, name='update_material'),
    path("materials/creatematerial/", views.create_material, name='create_material'),

    # PREPARATIONS
    path("preparations/", views.preparations_settings, name='preparations_settings'),
    path("preparations/editpreparation/<str:preparation_id>", views.edit_preparation, name='edit_preparation'),
    path("preparations/deletepreparation/<str:preparation_id>", views.delete_preparation, name='delete_preparation'),
    path("preparations/updatepreparation", views.update_preparation, name='update_preparation'),
    path("preparations/createpreparation/", views.create_preparation, name='create_preparation'),

    # USERS
    path("users/", views.users_settings, name='users_settings'),
    path("users/edituser/<str:user_id>", views.edit_user, name='edit_user'),
    path("users/deleteuser/<str:user_id>", views.delete_user, name='delete_user'),
    path("users/updateuser", views.update_user, name='update_user'),
    path("users/createuser/", views.create_user, name='create_user'),
]