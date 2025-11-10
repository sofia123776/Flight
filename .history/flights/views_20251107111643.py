from django.shortcuts import render
from . models import Flight

# Create your views here.
def flight(request):
    return render(request, "flights/flights.html",{
      "flights":Flight.objects.all()
   }) 

def flightid(request, flight_id):
    flight = Flight.objects.get(pk=flight_id)
    return render(request, "flights/flightid.html",{
        "flight":flight
    })