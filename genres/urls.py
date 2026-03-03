from django.http import HttpResponse
from django.urls import path

app_name = "genres"


def index(request):
    return HttpResponse("Genres app is configured.")


urlpatterns = [
    path("", index, name="index"),
]
