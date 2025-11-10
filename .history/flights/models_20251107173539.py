from django.db import models

# Create your models here.

class Airport(models.Model):
    code = models.CharField(max_length=3)
    city = models.CharField(max_length=64)

    def __str__(self):
        return f"{self.city} ({self.code})"
    
class Passenger(models.Model):
    first = models.CharField(max_length=64)
    last = models.CharField(max_length=64)
    passengers = models.ManyToManyField(Flight, blank=True, related_name="flights")

    def __str__(self):
        return f"{self.first} {self.last}"
    

class Flight(models.Model):
    origin = models.ForeignKey(Airport, on_delete=models.CASCADE, related_name="departures")
    destination = models.ForeignKey(Airport, on_delete=models.CASCADE, related_name="arrivals")
    duration = models.IntegerField()
    passengers = models.ManyToManyField(Passenger, blank=True, related_name="flights")

    

    def __str__(self):
        return f"{self.id}: {self.origin} to {self.destination}"
    


