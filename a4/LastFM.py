# lastfm.py

# Starter code for assignment 4 in ICS 32
# Programming with Software Libraries in Python

# Replace the following placeholders with your information.

# Katy Wu
# yeqiw1@uci.edu
# 70128981

import urllib, json
from urllib import request,error
from WebAPI import WebAPI
import ssl
ssl._create_default_https_context = ssl._create_stdlib_context

class LastFM(WebAPI):
    
    def __init__(self, artist="taylorswift"):
        self.artist = str(artist)
        self.apikey = "df5342e5dc39973264e73ee2163589f3"
        self.count = None
        self.name = None
        self.listeners = None
    
    #     if not self.apikey:
    #         raise ValueError("API key is not set. Please set the API key using set_apikey() method.")
    #     response = None
    #     data = None
    #     try:
    #         response = urllib.request.urlopen(url)
    #         music_response = response.read()
    #         music_response = music_response.decode(encoding='utf-8')
    #         data = json.loads(music_response)
            
    #     except urllib.error.HTTPError as e:
    #         if e.code == 404:
    #             print("Error: The LFM service is currently unavailable.")
    #         elif e.code == 503:
    #             print("Error: The LFM service is temporarily unavailable. Please try again later.")
    #         else:
    #             print('Failed to download contents of URL')
    #             print('Status code: {}'.format(e.code))
    #     except urllib.error.URLError as e:
    #         print(f"Failed to reach the server: {e.reason}")
    #     except json.JSONDecodeError as e:
    #         print("Failed to parse JSON response:", e)
    #     finally:
    #         if response != None:
    #             response.close()
    #             return data

    def load_data(self) -> None:
        """
        load data from the api url and assign them
        """
        url = f"https://ws.audioscrobbler.com/2.0/?method=artist.gettoptracks&artist={self.artist}&api_key={self.apikey}&format=json"
        count_list = []
        name_list = []
        listeners_list = []  

        data = LastFM._download_url(self, url)
        top_tracks = data['toptracks']['track']

        for track_data in top_tracks:
            count = track_data['playcount']
            name = track_data['name']
            track_listeners = track_data['listeners']  # Use a different variable name here
            
            count_list.append(count)
            name_list.append(name)
            listeners_list.append(track_listeners)  # Append the list of listeners for each track

        self.count = count_list
        self.name = name_list
        self.listeners = listeners_list


    def transclude(self, message:str) -> str:
        '''
        Replaces keywords in a message with associated API data.
        :param message: The message to transclude
        :returns: The transcluded message
        '''
        #TODO: write code necessary to transclude keywords in the message parameter with appropriate data from API
        orig_msg = message
        keyword = "@lastfm"
        new_msg = orig_msg
        if keyword in orig_msg:
            new_msg = orig_msg.replace(keyword, self.name[1])
        return new_msg

