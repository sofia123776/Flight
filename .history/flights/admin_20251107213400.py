from django.contrib import admin
from . models import Airport, Flight, Passenger

# Register your models here.
class PassengerAdmin(admin.ModelAdmin):
    list_display = ("first", "last")
    filter_horizontal = ("flights",)  # Add flights chooser on Passenger admin page

class FlightAdmin(admin.ModelAdmin):
    list_display = ("id", "origin", "destination", "duration")
    filter_horizontal = ("passengers",)  # Add passengers chooser on Flight admin page

admin.site.register(Airport)
admin.site.register(Flight, FlightAdmin)
admin.site.register(Passenger, PassengerAdmin)
