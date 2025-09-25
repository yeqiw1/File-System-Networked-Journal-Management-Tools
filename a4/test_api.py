from OpenWeather import OpenWeather
from LastFM import LastFM
import ssl
from WebAPI import WebAPI
import unittest
from unittest.mock import patch
ssl._create_default_https_context = ssl._create_stdlib_context


class TestAPI(unittest.TestCase):

    def test_load_json_data(self):
        
        data = {
            'coord': {'lon': -117.8387, 'lat': 33.6485},
            'weather': [{'id': 803, 'main': 'Clouds', 'description': 'broken clouds', 'icon': '04d'}],
            'main': {'temp': 294.3, 'temp_min': 290.25, 'temp_max': 297.4, 'humidity': 44},
            'wind': {'speed': 3.09},
            'clouds': {'all': 75},
            'sys': {'country': 'US', 'sunrise': 1710079663, 'sunset': 1710122125},
            'name': 'Irvine'
        }
        
        temperature = data['main']['temp']
        high_temperature = data['main']['temp_max']
        low_temperature = data['main']['temp_min']
        longitude = data['coord']['lon']
        latitude = data['coord']['lat']
        description = data['weather'][0]['description']
        humidity = data['main']['humidity']
        sunset = data['sys']['sunset']
        city = data['name']
        
        self.assertEqual(temperature, 294.3)
        self.assertEqual(high_temperature, 297.4)
        self.assertEqual(low_temperature, 290.25)
        self.assertEqual(longitude, -117.8387)
        self.assertEqual(latitude, 33.6485)
        self.assertEqual(description, 'broken clouds')
        self.assertEqual(humidity, 44)
        self.assertEqual(sunset, 1710122125)
        self.assertEqual(city, 'Irvine')


    def test_load_lastfm_data(self):
        """
        check if load data works
        """
        music = LastFM("taylorswift")
        url = f"https://ws.audioscrobbler.com/2.0/?method=artist.gettoptracks&artist=taylorswift&api_key=df5342e5dc39973264e73ee2163589f3&format=json"
        count_list = []
        name_list = []
        listeners_list = []  

        data = music._download_url(url)
        top_tracks = data['toptracks']['track']

        for track_data in top_tracks:
            count = track_data['playcount']
            name = track_data['name']
            track_listeners = track_data['listeners']  # Use a different variable name here
            
            count_list.append(count)
            name_list.append(name)
            listeners_list.append(track_listeners)

        music.load_data()

        self.assertEqual(music.count, count_list)
        self.assertEqual(music.name, name_list)
        self.assertEqual(music.listeners, listeners_list)

    def test_download_url(self):
        """
        Create an instance of WebAPI
        """
        open_weather = OpenWeather(92612, "US")
        sample_url = "http://api.openweathermap.org/data/2.5/weather?zip=92612,US&appid=6f0ec776eea3a73d8877760186be2eed"
        result = open_weather._download_url(sample_url)

        assert isinstance(result, dict), "Result should be a dictionary"
        self.assertIsNotNone(result, "Result should not be None")
        assert "coord" in result, "Key 'coord' should be present in the result"
        assert "main" in result, "Key 'main' should be present in the result"
        assert "weather" in result, "Key 'weather' should be present in the result"
        assert "base" in result, "Key 'base' should be present in the result"
        assert "visibility" in result, "Key 'visibility' should be present in the result"
        assert "sys" in result, "Key 'sys' should be present in the result"
        assert "name" in result, "Key 'name' should be present in the result"

    def test_http_error(self):
        """
        Create an instance of OpenWeather
        """
        open_weather = OpenWeather(92612, "US")
        invalid_url = "https://example.com/invalid"
        result = open_weather._download_url(invalid_url)
        """
        Assert that the result is None (since the request should fail)
        """
        self.assertIsNone(result, "Result should be None for HTTP error")

    
    def test_transclude(self):
        open_weather = OpenWeather(92612, "US") 
        lastfm = LastFM("taylorswift")
        open_weather.description = "snow"
        lastfm.name = ["Blank Space", "Shake it Off"]
        transclude_msg = open_weather.transclude("Testing the weather: @weather")
        transclude_msg2 = lastfm.transclude("Testing lastFM: @lastfm")
        self.assertEqual(transclude_msg, "Testing the weather: snow")
        self.assertEqual(transclude_msg2, "Testing lastFM: Shake it Off")
        

if __name__ == '__main__':
    unittest.main()


# #---------Testing OpenWeather API--------
# zipcode = "92697"
# ccode = "US"
# apikey = "6f0ec776eea3a73d8877760186be2eed"

# open_weather = OpenWeather(zipcode, ccode)
# open_weather.set_apikey(apikey)
# open_weather.load_data()

# print(f"The temperature for {zipcode} is {open_weather.temperature} degrees")
# print(f"The high for today in {zipcode} will be {open_weather.high_temperature} degrees")
# print(f"The low for today in {zipcode} will be {open_weather.low_temperature} degrees")
# print(f"The coordinates for {zipcode} are {open_weather.longitude} longitude and {open_weather.latitude} latitude")
# print(f"The current weather for {zipcode} is {open_weather.description}")
# print(f"The current humidity for {zipcode} is {open_weather.humidity}")
# print(f"The sun will set in {open_weather.city} at {open_weather.sunset}")

# #----------Testing LastFM-------------
# apikey = "df5342e5dc39973264e73ee2163589f3"
# artist = "taylorswift"
# music = LastFM(artist)
# music.set_apikey(apikey)
# music.load_data()

# print(f"The {artist}'s count is {music.count}")
# print(f"The name is {music.name}")
# print(f"The listeners are {music.listeners}")

# #----------------------------------------
# def test_api(message:str, apikey:str, webapi:WebAPI):
#     webapi.set_apikey(apikey)
#     webapi.load_data()
#     result = webapi.transclude(message)
#     print(result)


# open_weather = OpenWeather() #notice there are no params here...HINT: be sure to use parameter defaults!!!
# lastfm = LastFM()

# test_api("Testing the weather: @weather", "6f0ec776eea3a73d8877760186be2eed", open_weather)
# # expected output should include the original message transcluded with the default weather value for the @weather keyword.

# test_api("Testing lastFM: @lastfm", "df5342e5dc39973264e73ee2163589f3", lastfm)
# # expected output include the original message transcluded with the default music data assigned to the @lastfm keyword

