from django.shortcuts import render
from . models import Flight, Passenger

# Create your views here.
def index(request):
    return render(request, "flights/flights.html",{
      "flights":Flight.objects.all()
   }) 

def flight(request, flight_id, ):
    flight = Flight.objects.get(pk=flight_id)
    passengers = Passenger.objects.filter(passengers=flight)
    return render(request, "flights/flightid.html",{
        "flight":flight,
        "passengers": passengers
    })

