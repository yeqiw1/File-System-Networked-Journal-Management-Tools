# a3.py

# Starter code for assignment 3 in ICS 32 Programming with Software Libraries in Python

# Replace the following placeholders with your information.

# Katy Wu
# yeqiw1@uci.edu
# 70128981
import json 
import ds_client
import ds_protocol
import ui
import Profile
from pathlib import Path


def home_page():
    """
    This function prints the menu for the user
    """
    print("Welcome! Here is the input command menu:")
    print("type 'create' to create a dsu file")
    print("type 'load' to load a dsu file")
    print("type 'post' to post something online")
    print("type 'list' to list the file(s)")
    print("type 'read' to read a dsu file")
    print("type 'delete' to delete a dsu file")
    print("type 'admin' to enter admin mode")
    ui_input = input("please type your choice here: ")
    return ui_input


def main():
    ui_input = home_page()
    """
    The users enter the admin mode
    """
    if ui_input == "admin":
        print("Welcome to admin mode:")
        while True:    
            user_input = input()
            input_parts = user_input.strip().split()
            command = input_parts[0]

            if command == 'L':
                ui.l_options(input_parts)
            elif command == 'Q':
                break
            elif command == "C":
                userProfile, file_path = ui.create(input_parts)
            elif command == "R":
                ui.read_and_print_content(input_parts)
            elif command == "O":
                userProfile, file_path = ui.open_and_write(input_parts)
            elif command == "E":
                ui.command_e(input_parts, userProfile, file_path)
            elif command == "P":
                ui.command_p(input_parts, userProfile)
            elif command == "D":
                ui.delete(input_parts)
            else:
                print("The command is invalid")
    
    elif ui_input == "post":
        port = 3021
        server = str(input("Please enter your IP address: "))
        username = input("Please enter your username: ")
        password = input("Please enter your password: ")
        ask_bio = input("Do you want to enter a bio? (yes or no)")
        if ask_bio == "yes":
            bio = input("Please enter your bio: ")
        elif ask_bio == "no":
            print("ok.")
            bio = None
        else:
            print("Bio does not exist.")
            bio = None
        message = input("What do you want to post? ")
        
        if ds_client.send(server, port, username, password, message, bio):
            print(f"{username} posted successfully.")
        else:
            print("Failed to complete the operation.")
        

    elif ui_input == "create":
        
        def command_create():
            file_name = input("Great! What is the name of the file you would like to create? ")
            directory = input("What directory do you want to create the file in? ")
            userProfile, file_path  = ui.create_dsu(file_name, directory)
            #file_path, userProfile = ui.ask_user_info(file_name, directory)
            choice = input("Do you want to 'edit' or 'print' the file content? ")
            if choice == "edit":
                ui.command_e(userProfile, file_path)
            elif choice == "print":
                ui.command_p(userProfile)
            #if choice == "post":
                #message = "What do you want to post?"
                #ds_client.send(userProfile.dsuserver, 3021, userProfile.username, userProfile.password, message, userProfile.bio)
            else:
                print("The choice is invalid. Please enter 'edit' or 'print'.")
                command_create()
        
        command_create()
    
    elif ui_input == "load":
        def command_load():  
            file_path = input("Great! What is the path of the file you would like to load? ")
            userProfile, file_path = ui.load_profile(file_path)
            choice = input("Do you want to 'edit' or 'print' or 'post' the file content? \n'back' to the previous page\n")
            if choice == "edit":
                ui.command_e(userProfile, file_path)
            elif choice == "print":
                ui.command_p(userProfile)
            elif choice == "post":
                ip_address = input("Enter the IP address: ")
                if len(userProfile._posts) == 0:
                    print("There is no message to post.")
                else:
                    for i, post in enumerate(userProfile._posts):
                        print(str(i) + ": " + post["entry"])
                    while True:
                        post_id = input("Which post do you want? ")
                        if ui.check_int(post_id, len(userProfile._posts)):
                            break
                        else:
                            print("Invalid index!")
                    post_id = int(post_id)
                    message = userProfile._posts[post_id]["entry"]
                    ds_client.send(ip_address, 3021, userProfile.username, userProfile.password, message, userProfile.bio)
                    command_load()
            elif choice == "back":
                command_load()
            else:
                print("The choice is invalid.")
                command_load()
        
        command_load()

    elif ui_input == "list":
        print("Welcome to the file system inspector!")
        path = input("Great! What is the path of the folder that you want to inspect? ")
        ui.list_out(path)
        main()
        
    elif ui_input == "read":
        path = input("What is the path of the dsu file you want to read? ")
        ui.read_content(path)
        print()
        choice = input("type 'back' to go back to the home page, 'q' to quit: ")
        if choice == "back":
            main()
        else:
            exit()

    elif ui_input == "delete":
        file_path = input("What is the path of the dsu file you want to delete? ")
        ui.delete_file(file_path)
        main()
    
    else:
        print("Please enter a valid command.")
        print()
        main()


if __name__=="__main__":
    main()
