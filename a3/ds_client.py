# Starter code for assignment 3 in ICS 32 Programming with Software Libraries in Python

# Replace the following placeholders with your information.

# Katy Wu
# yeqiw1@uci.edu
# 70128981

import socket
import json
import ds_protocol


def send(server:str, port:int, username:str, password:str, message:str, bio:str=None):
  '''
  The send function joins a ds server and sends a message, bio, or both

  :param server: The ip address for the ICS 32 DS server.
  :param port: The port where the ICS 32 DS server is accepting connections.
  :param username: The user name to be assigned to the message.
  :param password: The password associated with the username.
  :param message: The message to be sent to the server.
  :param bio: Optional, a bio for the user.
  '''
  try:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
      client.connect((server, port))

      print(f"client connected to {server} on {port}")

      join_msg = ds_protocol.join(username, password)

      send = client.makefile('w')
      recv = client.makefile('r')

      
      send.write(join_msg + '\r\n')
      send.flush()

      resp = recv.readline()
      print(resp)

      user_token = json.loads(resp)["response"]["token"]
      
      post_msg = ds_protocol.post(user_token, message)
      send.write(post_msg + '\r\n')
      send.flush()

      if bio and not bio == "" and not bio.isspace():
        bio_msg = ds_protocol.bio(user_token, bio)
        send.write(bio_msg + '\r\n')
        send.flush()
      elif bio == None:
        return True
      else:
        print("Invalid bio.")
      
      return True
    
  except Exception as e:
    print(f'Error: {e}')
    return False

if __name__ == "__main__":
    server = "168.235.86.101"
    port = 3021
    username = "Macha"
    password = "katywu"
    message = "im sng50 rn"
    bio = "mwer"

    if send(server, port, username, password, message, bio):
        print(f"{username} posted successfully.")
    else:
        print("Failed to complete the operation.")
#server = "168.235.86.101" # replace with actual server ip address
#port = 3021 # replace with actual port
#send(server, port, "Matcha", "katywu1023", "Matcha bingsoo is delicious.", "I am matcha princess")

