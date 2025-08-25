from django.contrib import admin
from django.urls import path
from mainapp.views import home
from django.contrib import admin

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", home),
]
