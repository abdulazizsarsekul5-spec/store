from django import forms


class NewsletterForm(forms.Form):
    email = forms.EmailField(max_length=254)
