from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.ste.urls),
    path('event/', include('event.urls')),
    path('order/', include('order.urls')),
    path('payment/', include('payment.urls'))
]