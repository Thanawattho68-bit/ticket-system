from django.shortcuts import render
from .models import Orders

# Create your views here.

def order_list_views(request):
    all_order = Orders.objects.all()
    context = {'datas': all_order}
    return render(request, "orders/orders_list.html", context)