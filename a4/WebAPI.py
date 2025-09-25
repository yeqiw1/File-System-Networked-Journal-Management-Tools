# webapi.py

# Starter code for assignment 4 in ICS 32
# Programming with Software Libraries in Python

# Replace the following placeholders with your information.

# Katy Wu
# yeqiw1@uci.edu
# 70128981

from abc import ABC, abstractmethod
import urllib.request
from urllib import request,error
import urllib, json

class WebAPI(ABC):

  def _download_url(self, url: str) -> dict:
    response = None
    try:
        response = urllib.request.urlopen(url)
        weather_response = response.read()
        data = json.loads(weather_response)
    
    except urllib.error.HTTPError as e:
        if e.code == 404:
            print("Error: The weather service is currently unavailable.")
        elif e.code == 503:
            print("Error: The weather service is temporarily unavailable. Please try again later.")
        else:
            print('Failed to download contents of URL')
            print('Status code: {}'.format(e.code))
    except urllib.error.URLError as e:
        print(f"Failed to reach the server: {e.reason}")
    except json.JSONDecodeError as e:
        print("Failed to parse JSON response:", e)
    finally:
        if response != None:
            response.close()
            return data
    pass

  def set_apikey(self, apikey:str) -> None:
    self.apikey = apikey

  @abstractmethod
  def load_data(self):
    pass

  @abstractmethod
  def transclude(self, message:str) -> str:
    pass
