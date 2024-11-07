from django import forms
from django.forms import modelformset_factory
from .models import PurchaseOrder
from django.utils.translation import gettext_lazy as _

class OrderForm(forms.ModelForm):
    class Meta:
        model = PurchaseOrder
        fields = ["state_fk", "customer", "phone", "email"]
        labels = {
            "state_fk" : _("État"),
            "customer" : _("Client"),
            "phono" : _("Téléphone"),
            "email" : _("Courriel")
        }