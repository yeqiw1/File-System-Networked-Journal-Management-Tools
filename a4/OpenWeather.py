# openweather.py

# Starter code for assignment 4 in ICS 32
# Programming with Software Libraries in Python

# Replace the following placeholders with your information.

# Katy Wu
# yeqiw1@uci.edu
# 70128981


import urllib, json
import urllib.request
from urllib import request,error
from WebAPI import WebAPI


class OpenWeather(WebAPI):
    
    def __init__(self, zip="92612", ccode="US"):
        self.zip = zip 
        self.ccode = ccode 
        self.apikey = "6f0ec776eea3a73d8877760186be2eed"
        self.temperature = None
        self.high_temperature = None
        self.low_temperature = None
        self.longitude = None
        self.latitude = None
        self.description = None
        self.humidity = None
        self.sunset = None
        self.city = None


    def load_data(self) -> None:
        """
        Calls the web api using the required values and stores the response in class data attributes.
        """
        url = f"http://api.openweathermap.org/data/2.5/weather?zip={self.zip},{self.ccode}&appid={self.apikey}"
        data = OpenWeather._download_url(self, url)
        self.temperature = data['main']['temp']
        self.high_temperature = data['main']['temp_max']
        self.low_temperature = data['main']['temp_min']
        self.longitude = data['coord']['lon']
        self.latitude = data['coord']['lat']
        self.description = data['weather'][0]['description']
        self.humidity = data['main']['humidity']
        self.sunset = data['sys']['sunset']
        self.city = data['name']


    def transclude(self, message:str) -> str:
        '''
        Replaces keywords in a message with associated API data.
        :param message: The message to transclude
        :returns: The transcluded message
        '''
        orig_msg = message
        keyword = "@weather"
        new_msg = orig_msg
        if keyword in orig_msg:
            new_msg = orig_msg.replace(keyword, self.description)
        return str(new_msg)
