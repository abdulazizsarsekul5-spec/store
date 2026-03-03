from django.contrib import messages
from django.contrib.auth.views import LoginView
from django.contrib.auth import login, logout
from django.contrib.auth.models import Group
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.utils import timezone
from django.utils.translation import gettext as _
from datetime import timedelta

from products.models import Order, ProductReview, WishlistItem

from .forms import (
    StyledAuthenticationForm,
    UserProfileForm,
    UserRegisterForm,
    UserUpdateForm,
)
from .models import UserProfile

LOGIN_ATTEMPT_LIMIT = 5
LOGIN_BLOCK_SECONDS = 300


def _safe_next_url(request, default_url_name):
    candidate = request.POST.get("next") or request.GET.get("next")
    if candidate and url_has_allowed_host_and_scheme(
        url=candidate,
        allowed_hosts={request.get_host()},
        require_https=request.is_secure(),
    ):
        return candidate
    return default_url_name


def index(request):
    if request.user.is_authenticated:
        return redirect("users:profile")
    return redirect("users:login")


def page(request):
    return render(request, "users/index.html")


def register(request):
    if request.user.is_authenticated:
        return redirect("users:profile")

    if request.method == "POST":
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            customer_group, _created = Group.objects.get_or_create(name="customer")
            user.groups.add(customer_group)
            login(request, user)
            messages.success(request, _("Registration completed."))
            next_target = _safe_next_url(request, "users:profile")
            return redirect(next_target)
    else:
        form = UserRegisterForm()

    return render(request, "users/register.html", {"form": form})


class ThrottledLoginView(LoginView):
    authentication_form = StyledAuthenticationForm

    def _get_state(self):
        return self.request.session.get("login_throttle_state", {})

    def _save_state(self, state):
        self.request.session["login_throttle_state"] = state
        self.request.session.modified = True

    def _clear_state(self):
        self.request.session.pop("login_throttle_state", None)
        self.request.session.modified = True

    def _is_blocked(self):
        state = self._get_state()
        lock_until = state.get("lock_until")
        if not lock_until:
            return False
        return timezone.now().timestamp() < lock_until

    def dispatch(self, request, *args, **kwargs):
        if self._is_blocked():
            messages.error(
                request,
                _("Too many failed login attempts. Please try again in a few minutes."),
            )
            form = self.get_form()
            return self.render_to_response(self.get_context_data(form=form))
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        self._clear_state()
        return super().form_valid(form)

    def form_invalid(self, form):
        state = self._get_state()
        failed_attempts = int(state.get("failed_attempts", 0)) + 1
        state["failed_attempts"] = failed_attempts
        if failed_attempts >= LOGIN_ATTEMPT_LIMIT:
            state["lock_until"] = (
                timezone.now() + timedelta(seconds=LOGIN_BLOCK_SECONDS)
            ).timestamp()
            messages.error(
                self.request,
                _("Too many failed login attempts. Please try again in a few minutes."),
            )
        self._save_state(state)
        return super().form_invalid(form)


@login_required
def profile(request):
    profile_obj, _created = UserProfile.objects.get_or_create(user=request.user)

    if request.method == "POST":
        form = UserUpdateForm(request.POST, instance=request.user)
        profile_form = UserProfileForm(
            request.POST,
            request.FILES,
            instance=profile_obj,
        )
        if form.is_valid() and profile_form.is_valid():
            form.save()
            profile_form.save()
            messages.success(request, _("Profile updated."))
            return redirect("users:profile")
    else:
        form = UserUpdateForm(instance=request.user)
        profile_form = UserProfileForm(instance=profile_obj)

    recent_orders = Order.objects.filter(user=request.user).order_by("-created_at")[:5]
    wishlist_items = (
        WishlistItem.objects.select_related("product")
        .filter(user=request.user)
        .order_by("-created_at")[:5]
    )
    reviews = (
        ProductReview.objects.select_related("product")
        .filter(user=request.user)
        .order_by("-created_at")[:5]
    )

    context = {
        "user_obj": request.user,
        "form": form,
        "profile_form": profile_form,
        "recent_orders": recent_orders,
        "wishlist_items": wishlist_items,
        "reviews": reviews,
    }
    return render(request, "users/profile.html", context)


def logout_view(request):
    if request.method == "POST":
        logout(request)
        messages.info(request, _("You have been logged out."))
        next_target = _safe_next_url(request, "core:home")
        return redirect(next_target)
    return render(request, "users/logout_confirm.html")
