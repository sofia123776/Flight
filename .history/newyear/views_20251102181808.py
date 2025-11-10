from django.shortcuts import render
import datetime

# Create your views here.
def anniversary(request):
    now = datetime.datetime.now()
    return render (request, 'anniversary/index.html',{
        "newyear":now.month ==1 and now.day == 1 
    }
    )