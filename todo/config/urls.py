from django.contrib import admin
from django.shortcuts import redirect
from django.urls import include, path

urlpatterns = [
    path("", lambda request: redirect("shelter:menu")),
    path("admin/", admin.site.urls),
    path("animals/", include("shelter.urls")),
]