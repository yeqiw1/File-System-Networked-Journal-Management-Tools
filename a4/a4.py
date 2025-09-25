# a4.py

# Katy Wu
# yeqiw1@uci.edu
# 70128981

from OpenWeather import OpenWeather
from LastFM import LastFM
import ssl
import ds_client
import ui
from pathlib import Path

ssl._create_default_https_context = ssl._create_stdlib_context


def main():
    ui_input = ui.home_page()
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
        ui.publishing()

    elif ui_input == "create":
        
        def command_create():
            file_name = input("Great! What is the name of the file you would like to create? ")
            directory = input("What directory do you want to create the file in? ")
            userProfile, file_path  = ui.create_dsu(file_name, directory)
            userProfile, file_path = ui.load_profile(file_path)
            choice = input("Do you want to 'edit' or 'print' or 'post' the file content? \n'back' to the previous page\n")
            if choice == "edit":
                ui.command_ee(userProfile, file_path)
            elif choice == "print":
                ui.command_p(userProfile)
            elif choice == "post":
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
                    ds_client.send(userProfile.dsuserver, 3021, userProfile.username, userProfile.password, message, userProfile.bio)            
        
        command_create()
    
    elif ui_input == "load":
        filepath = input("Great! What is the path of the file you would like to load? ")
        def command_load():  
            userProfile, file_path = ui.load_profile(filepath)
            choice = input("Do you want to 'edit' or 'print' or 'post' the file content? \n'back' to the previous page\n")
            if choice == "edit":
                ui.command_ee(userProfile, file_path)
            elif choice == "print":
                ui.command_p(userProfile)
            elif choice == "post":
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
                    ds_client.send(userProfile.dsuserver, 3021, userProfile.username, userProfile.password, message, userProfile.bio)
                    command_load()
            elif choice == "back":
                main()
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

