from django.shortcuts import render
from .models import Event

# Create your views here.
def events_list(request):
    all_events = Event.objects.all()
    context = {'datas': all_events}
    return render(request, "events/events_list.html", context)