from __future__ import annotations

from django import forms
from django.utils.translation import gettext_lazy as _

from products.models import Payment


class CheckoutForm(forms.Form):
    city = forms.CharField(label=_("City"), max_length=120)
    street = forms.CharField(label=_("Street"), max_length=220)
    house = forms.CharField(label=_("House"), max_length=40, required=False)
    apartment = forms.CharField(label=_("Apartment"), max_length=40, required=False)
    postal_code = forms.CharField(label=_("Postal code"), max_length=24, required=False)
    phone = forms.CharField(label=_("Phone"), max_length=40)
    comment = forms.CharField(
        label=_("Comment"),
        required=False,
        widget=forms.Textarea(attrs={"rows": 3}),
    )
    payment_method = forms.ChoiceField(
        label=_("Payment method"),
        choices=Payment.METHOD_CHOICES,
    )
    card_name = forms.CharField(
        label=_("Cardholder name"),
        max_length=120,
        required=False,
    )
    card_number = forms.CharField(
        label=_("Card number"),
        max_length=19,
        required=False,
    )
    card_expiry = forms.CharField(
        label=_("Expiry date (MM/YY)"),
        max_length=7,
        required=False,
    )
    card_cvc = forms.CharField(
        label=_("CVC"),
        max_length=4,
        required=False,
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            if isinstance(field.widget, forms.Select):
                field.widget.attrs.setdefault("class", "form-select")
            else:
                field.widget.attrs.setdefault("class", "form-control")

        self.fields["card_name"].widget.attrs.setdefault(
            "placeholder", _("Name on card")
        )
        self.fields["card_number"].widget.attrs.update(
            {"inputmode": "numeric", "autocomplete": "cc-number", "placeholder": "1234 5678 9012 3456"}
        )
        self.fields["card_expiry"].widget.attrs.update(
            {"inputmode": "numeric", "autocomplete": "cc-exp", "placeholder": "MM/YY"}
        )
        self.fields["card_cvc"].widget.attrs.update(
            {"inputmode": "numeric", "autocomplete": "cc-csc", "placeholder": "CVC"}
        )

    def clean(self):
        cleaned = super().clean()
        method = cleaned.get("payment_method")
        if method != Payment.METHOD_CARD:
            return cleaned

        card_name = (cleaned.get("card_name") or "").strip()
        card_number = (cleaned.get("card_number") or "").strip().replace(" ", "")
        card_expiry = (cleaned.get("card_expiry") or "").strip()
        card_cvc = (cleaned.get("card_cvc") or "").strip()

        if not card_name:
            self.add_error("card_name", _("Cardholder name is required."))

        if not card_number.isdigit() or not (13 <= len(card_number) <= 19):
            self.add_error("card_number", _("Enter a valid card number."))

        if not card_cvc.isdigit() or not (3 <= len(card_cvc) <= 4):
            self.add_error("card_cvc", _("Enter a valid CVC."))

        if "/" not in card_expiry:
            self.add_error("card_expiry", _("Enter expiry as MM/YY."))
        else:
            parts = card_expiry.split("/")
            if len(parts) != 2:
                self.add_error("card_expiry", _("Enter expiry as MM/YY."))
            else:
                mm, yy = parts[0].strip(), parts[1].strip()
                if not (mm.isdigit() and yy.isdigit()):
                    self.add_error("card_expiry", _("Enter expiry as MM/YY."))
                else:
                    month = int(mm)
                    if month < 1 or month > 12:
                        self.add_error("card_expiry", _("Enter a valid expiry month."))

        return cleaned
