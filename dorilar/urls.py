from django.urls import path
from .views import dori_nomi
urlpatterns = [
    path('home-page/', dori_nomi)
]
