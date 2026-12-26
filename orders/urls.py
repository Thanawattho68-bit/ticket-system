from django.urls import path
from . import views

urlpatterns = [
    path("", views.order_list_views, name='order_list')
]