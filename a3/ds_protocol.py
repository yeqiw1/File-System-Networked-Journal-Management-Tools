# ds_protocol.py

# Starter code for assignment 3 in ICS 32 Programming with Software Libraries in Python

# Replace the following placeholders with your information.

# Katy Wu
# yeqiw1@uci.edu
# 70128981

import json
from collections import namedtuple
from Profile import Post


ServerResponse = namedtuple('ServerResponse', ['type', 'msg', 'token'])


def extract_json(json_msg:str) -> ServerResponse:
    '''
    Call the json.loads function on a json string and convert it to a DataTuple object
    '''
    try:
      json_obj = json.loads(json_msg)
      response = json_obj['response']
      type = response['type']
      msg = response['message']
      token = response['token']
      print("token: ", token)
    except json.JSONDecodeError:
      print("Json cannot be decoded.")

    return ServerResponse(type, msg, token)


def join(username, password):
    '''
    join the username and password together
    '''
    join_msg = json.dumps({
        "join": {
            "username": username,
            "password": password,
            "token": ""
        }
    })
    return join_msg


def post(token, message):
    '''
    post with message and timstamp
    '''
    new_post = Post(entry=message)
    post_msg = json.dumps({
        "token": token,
        "post": {
            "entry": message,
            "timestamp": new_post.timestamp
        }
    })
    return post_msg


def bio(token, bio):
    '''
    publish bio with timestamp
    '''
    new_bio = Post(entry=bio)
    bio_msg = json.dumps({
        "token": token,
        "bio": {
            "entry": bio,
            "timestamp": new_bio.timestamp
        }
    })
    return bio_msg