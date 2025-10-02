from django.shortcuts import render
from django.contrib import messages
import requests
import datetime


def home(request):
    if 'city' in request.POST:
        city = request.POST['city']
    else:
        city = 'Dhaka'

    url = 'https://api.openweathermap.org/data/2.5/weather'
    PARAMS = {
        'q': city,
        'appid': 'cd20c9c92a3d243a94c3bd10705e6d71',
        'units': 'metric'
    }

    # Use requests, not request
    response = requests.get(url, params=PARAMS)   # use the requests library
    data = response.json()

    # Handle invalid city or API errors safely
    if data.get("cod") != 200:
        messages.error(request, f"City '{city}' not found!")
        description, icon, temp = "N/A", "", "N/A"
    else:
        description = data['weather'][0]['description']
        icon = data['weather'][0]['icon']
        temp = data['main']['temp']

    day = datetime.date.today()

    return render(request, 'index.html', {
        'description': description,
        'icon': icon,
        'temp': temp,
        'day': day,
        'city': city
    })
