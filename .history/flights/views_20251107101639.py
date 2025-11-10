from django.shortcuts import render
from . models import Flight

# Create your views here.
def flight(request):
    return render(request, "flights/flights.html",{
      "flight":Flight.objects.all()
   }) 