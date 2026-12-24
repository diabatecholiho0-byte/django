from django.urls import path
from . import views

urlpatterns = [
  path('', views.list_produit, name='list_produit'),
]