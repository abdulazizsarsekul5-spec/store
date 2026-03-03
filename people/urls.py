from django.http import HttpResponse
from django.urls import path

app_name = "people"


def index(request):
    return HttpResponse("People app is configured.")


urlpatterns = [
    path("", index, name="index"),
]
