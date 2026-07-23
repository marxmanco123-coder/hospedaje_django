from django.contrib import admin
from django.urls import path, include
from hospedaje import views as hospedaje_views
from django.contrib.auth import views as auth_views


urlpatterns = [

    path(
        "admin/",
        admin.site.urls
    ),


    path(
        "login/",
        hospedaje_views.CustomLoginView.as_view(),
        name="login"
    ),


    path(
        "logout/",
        auth_views.LogoutView.as_view(),
        name="logout"
    ),


    path(
        "",
        include("hospedaje.urls")
    ),

]