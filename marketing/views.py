from django.contrib import messages
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.utils.translation import gettext as _
from django.views.decorators.http import require_POST

from .forms import NewsletterForm


def index(request):
    return render(request, "marketing/index.html")


@require_POST
def subscribe(request):
    form = NewsletterForm(request.POST)
    if form.is_valid():
        messages.success(request, _("Subscription successful. We will send updates to your email."))
    else:
        messages.error(request, _("Please enter a valid email address."))

    next_url = request.POST.get("next", "").strip()
    if next_url and url_has_allowed_host_and_scheme(
        url=next_url,
        allowed_hosts={request.get_host()},
        require_https=request.is_secure(),
    ):
        return redirect(next_url)

    return redirect("core:home")
