# ui.py

# Katy Wu
# yeqiw1@uci.edu
# 70128981

from pathlib import Path
from Profile import Profile, Post
import ds_client
from OpenWeather import OpenWeather
from LastFM import LastFM


def recursive_all(path):
    """
    print all the files and directories recursively
    """
    for entry in path.iterdir():
        if entry.is_file():
            print(entry)
        elif entry.is_dir():
            print(entry)
            recursive_all(entry)


def recursive_file(path):
    """ 
    print out all the files recursively
    """
    for entry in path.iterdir():
        if entry.is_file():
            print(entry)
        elif entry.is_dir():
            recursive_file(entry)


def recursive_extension(path, args):
    """
    print out all the files with given extension recursively
    """
    extension_index = args.index('-e') + 1
    for entry in path.iterdir():
        if entry.is_file() and entry.suffix == "." + args[extension_index]:
            print(entry)
        elif entry.is_dir():
            recursive_extension(entry, args)


def recursive_specific(path, args):
    """
    print out all the files with specific given name recursively
    """
    filename_index = args.index('-s') + 1
    specific_file = str(args[filename_index])
    for entry in path.iterdir():
        entry_path = str(entry)
        if entry.is_file() and specific_file in entry_path:
            print(entry)
        elif entry.is_dir():
            recursive_specific(entry, args)


def l_options(args):
    """
    this function include all the code for sub commands of command L
    """
    myPath = Path(args[1])
    if "-r" in args:
        if "-f" in args:
            recursive_file(myPath)
        elif "-e" in args:
            recursive_extension(myPath, args)
        elif "-s" in args:
            recursive_specific(myPath, args)
        else:
            recursive_all(myPath)    
    elif "-f" in args:
        for entry in myPath.iterdir():
            if entry.is_file():
                print(entry)
    elif "-s" in args:
        filename_index = args.index('-s') + 1
        specific_file = str(args[filename_index])
        for entry in myPath.iterdir():
            entry_path = str(entry)
            if specific_file in entry_path:
                print(entry)
    elif "-e" in args: 
        extension_index = args.index('-e') + 1
        for entry in myPath.iterdir():
            if entry.suffix == "." + args[extension_index]:
                print(entry)
    else: 
        for entry in myPath.iterdir():
            if entry.is_file():
                print(entry)
        for entry in myPath.iterdir():
            if entry.is_dir():
                print(entry)


def delete(args):
    """
    delete the dsu file by using command D
    """
    if len(args) != 2:
        print("ERROR")
    else:
        file_path = Path(args[1])
        # check if the file is a dsu file.
        if file_path.suffix != '.dsu':
            print("ERROR")
            return
        file_path.unlink()
        print(f"{file_path} DELETED")


def read_and_print_content(args):
    """
    read the content of dsu file and print it in the output
    """
    try:   
        file_path = Path(args[1])
        # check if the file is a dsu file.
        if file_path.suffix != '.dsu' or (not file_path.exists()):
            raise FileNotFoundError("File not found or not a .dsu file")
        # check if the file is empty.
        elif file_path.stat().st_size == 0:
            print("The dsu file is empty.")
            return
        else:
            with file_path.open('r') as file:
                content = file.read().splitlines()
                non_empty_lines = [line for line in content if line.strip()]
                print('\n'.join(non_empty_lines))
    except FileNotFoundError as e:
        print("Error:", e)


def create(args):
    """
    check if -n is with the command C. 
    if -n is in the input, then create a dsu file.
    if -n is not in the input when user enter command C, then the system will print "ERROR"
    """
    directory_path = Path(args[1])
    file_name = args[3]
    profile = Profile()
    new_file = directory_path / f"{file_name}.dsu"
    name_index = args.index('-n') + 1
    
    if new_file.exists():
        return load(args)
    else:
        if "-n" in args:
            new_Path = Path(new_file)
            new_Path.touch()
            # create_dsu(Path(args[1]), args[name_index])
            return admin_ask_user_info(args)
        else:
            print("ERROR")
    

def access_specific_path(args):
    """
    access the path for the new created dsu file
    """
    myPath = Path(args[1])
    filename_index = args.index('-n') + 1
    specific_file = str(args[filename_index])
    for entry in myPath.iterdir():
        entry_path = str(entry)
        if specific_file in entry_path:
            return entry


def admin_ask_user_info(args):
    """
    implement of C command.
    ask for user information, store the profile
    """
    file_path = Path(args[1]) / f"{args[3]}.dsu"
    file_path.parent.mkdir(parents=True, exist_ok=True) 
    file_path.touch()
    while True:
        username = input("Enter your username: ")
        if ' ' not in username:
            break
        else:
            print("Username cannot contain spaces. Please try again.")
    while True:       
        password = input("Enter your password: ")
        if ' ' not in password:
            break
        else:
            print("Password cannot contain spaces. Please try again.")
    bio = input("Briefly describe yourself: ")
    if "@weather" in bio:
        openWeatherObject = OpenWeather()
        openWeatherObject.load_data()
        bio = openWeatherObject.transclude(bio)
    if "@lastfm" in bio:
        lastfm = LastFM()
        lastfm.load_data()
        bio = lastfm.transclude(bio)
    userProfile = Profile(dsuserver=None, username=username, password=password)
    userProfile.bio = bio
    userProfile.save_profile(str(file_path))
    print(f"User profile is saved to {args[3]}!")
    return file_path, userProfile


def open_and_write(args):
    """
    open or load the dsu file
    """
    file_path = Path(args[1])
    profile = Profile()
    profile.load_profile(file_path)
    print("The file you wanted successfully loaded.")
    print(f"Hello {profile.username}, you can write anything in your journal! ")
    return profile, file_path


def load(args):
    directory_path = Path(args[1])
    file_path = directory_path / f"{args[3]}.dsu"
    userProfile = Profile()
    userProfile.load_profile(file_path)
    print("The file you wanted successfully loaded.")
    print(f"Hello {userProfile.username}, you can write anything in your journal! ")
    return userProfile, file_path


def command_e(args, userProfile, file_path):
    """
    this function includes all the sub commands for E
    """
    if "-usr" in args:
        user_index = args.index('-usr') + 1
        userProfile.username = args[user_index] 
    if "-pwd" in args:
        pwd_index = args.index('-pwd') + 1
        password = args[pwd_index]
        userProfile.password = password
    if "-bio" in args:
        bio_index = args.index('-bio') + 1
        bio = ' '.join(args[bio_index:])
        userProfile.bio = bio
    if "-addpost" in args:
        add_post_index = args.index('-addpost') + 1
        entry = args[add_post_index::]
        entry = " ".join(entry)
        if "@weather" in entry:
            openWeatherObject = OpenWeather()
            openWeatherObject.load_data()
            entry = openWeatherObject.transclude(entry)
        if "@lastfm" in entry:
            lastfm = LastFM()
            lastfm.load_data()
            entry = lastfm.transclude(entry)       
        post = Post(entry=entry)
        userProfile.add_post(post=post)
        print(f"{entry}, is added")
    if "-delpost" in args:
        post_id_index = args.index('-delpost') + 1
        if post_id_index < len(args):
            post_id = int(args[post_id_index])
            # Ensure the post_id is within the valid range
            if post_id >= 0 and post_id < len(userProfile._posts):
                del userProfile._posts[post_id]
                print(f"post{post_id} is deleted.")
                userProfile.save_profile(file_path)
            else:
                print("Invalid post ID.")
        else:
            print("Post ID not provided.")
    # save the changes after the editing.
    userProfile.save_profile(file_path)


def command_p(args, userProfile):
    # this function includes all the sub commands for P
    if "-usr" in args:
        print(f"Username: {userProfile.username}")
    if "-pwd" in args:
        print(f"Password: {userProfile.password}")
    if "-bio" in args:
        print(f"Bio: {userProfile.bio}")
    if "-posts" in args:
        for post in userProfile._posts:
            print(f"Posts: {post}")
    if "-post" in args:
        post_id_index = args.index('-post') + 1
        # check if the index is in bound.
        if post_id_index < len(args):
            post_id = int(args[post_id_index])
            if post_id >= 0 and post_id < len(userProfile._posts):
                print(f"Post {post_id}: {userProfile._posts[post_id]}")
            else:
                print("Invalid post ID.")
        else:
            print("Post ID not provided.")
    if "-all" in args:
        print("Username:", userProfile.username)
        print("Password:", userProfile.password)
        print("Bio:", userProfile.bio)
        print("Posts:")
        for post in userProfile._posts:
            print(post)


def create_dsu(file_name, directory):
    # create dsu file.
    directory_path = Path(directory)
    new_file = directory_path / f"{file_name}.dsu"
    userProfile = Profile()
    # check if the dsu file exists or not 
    if new_file.exists():
        return load_profile(new_file)
    else:   
        new_file.touch()  
        print(f"{file_name} is created!")
        return ask_user_info(file_name, directory)
       

def ask_user_info(file_name, directory):
    """
    ask for user information, store the profile
    """
    directory_path = Path(directory)
    file_path = directory_path / f"{file_name}.dsu"
    file_path.parent.mkdir(parents=True, exist_ok=True) 
    file_path.touch()
    ip_address = input("Enter the server IP address: ")
    while True:
        username = input("Enter your username: ")
        # check if username contains space.
        if ' ' not in username:
            break
        else:
            print("Username cannot contain spaces. Please try again.")
    while True:
        # check if password contains space.       
        password = input("Enter your password: ")
        if ' ' not in password:
            break
        else:
            print("Password cannot contain spaces. Please try again.")
    bio = input("Briefly describe yourself: ")
    bio = transcluded(bio)
    userProfile = Profile(dsuserver=ip_address, username=username, password=password)
    userProfile.bio = bio
    entry = input("What do you want to write in your post? ")
    entry = transcluded(entry)
    post = Post(entry=entry)
    userProfile.add_post(post=post)
    userProfile.save_profile(str(file_path))
    print(f"User profile is saved to {file_name}!")
    return userProfile, file_path


def e_command_menu():
    """
    print sub command menu for e to guide the user
    """
    print("type 'usr' to edit the username:")
    print("type 'pwd' to edit the password:")
    print("type 'bio' to edit the bio:")
    print("type 'add' to add a post:")
    print("type 'delete' to delete a post:")
    print("type 'quit' to quit the program:")


def command_ee(userProfile, file_path):
    while True:
        print()
        e_command_menu()
        print()
        user_choice = input("Please enter your choice here: ")
    
        if user_choice == "usr":
            new_usr = input("What is the new username? ")
            if " " in new_usr:
                print("The username should not contain space.")
            else:
                userProfile.username = new_usr
                print("New change is saved to the profile.")
        elif user_choice == "pwd":
            new_pwd = input("What is the new password? ")
            if " " in new_usr:
                print("The password should not contain space.")
            else:
                userProfile.password = new_pwd
                print("New change is saved to the profile.")
        elif user_choice == "bio":
            new_bio = input("What is the new bio? ")
            new_bio = transcluded(new_bio)
            userProfile.bio = new_bio
            print("New change is saved to the profile.")
        elif user_choice == "add":
            entry = input("What do you want to write in your post? ")
            entry = transcluded(entry)
            post = Post(entry=entry)
            userProfile.add_post(post=post)
            print("Post added.")
        elif user_choice == "delete":
            post_id = int(input("What is the id of the post you want to delete? "))
            if post_id >= 0 and post_id < len(userProfile._posts):
                del userProfile._posts[post_id]
                print("Post deleted.")
            else:
                print("Check the post id again.")
        elif user_choice == "quit":
            break
        else:
            print(f"The command '{user_choice}' is invalid.")
            command_e(userProfile, file_path)
        userProfile.save_profile(file_path)


def p_command_menu():
    print("type 'usr' to print the username:")
    print("type 'pwd' to print the password:")
    print("type 'bio' to print the bio:")
    print("type 'post' to print a post by id:")
    print("type 'allpost' to print all the posts:")
    print("type 'everything' to print all content in the file:")
    print("type 'quit' to exit the program.")


def command_p(userProfile):
    while True:
        print()
        p_command_menu()
        print()
        user_choice = input("Type your choice here: ")   
        if user_choice == "usr":
            print(f"Username: {userProfile.username}")
        elif user_choice == "pwd":
            print(f"Password: {userProfile.password}")
        elif user_choice == "bio":
            print(f"Bio: {userProfile.bio}")
        elif user_choice == "allpost":
            for post in userProfile._posts:
                print(f"Posts: {post}")
        elif user_choice == "post":
            post_id = int(input("What is the id of the post? "))
            if post_id >= 0 and post_id < len(userProfile._posts):
                print(f"Post {post_id}: {userProfile._posts[post_id]}")
            else:
                print("Invalid post ID.")
        elif user_choice == "everything":
            print("Username:", userProfile.username)
            print("Password:", userProfile.password)
            print("Bio:", userProfile.bio)
            print("Posts:")
            for post in userProfile._posts:
                print(post)
        elif user_choice == "quit":
            break
        else:
            print(f"The command '{user_choice}' is invalid.")
            command_p(userProfile)


def load_profile(file_path):
    file_path = Path(file_path)
    userProfile = Profile()
    if file_path.exists() and file_path.suffix == '.dsu':
        userProfile.load_profile(file_path)
        print("The file is successfully loaded.")
        print(f"Hello {userProfile.username}, you can write anything in your journal! ")
    else:
        print("Please enter a valid path for the dsu file.")
        ask = input("Do you want to enter another file path? (yes or no)")
        if ask == "yes":
            again = input("Please enter the file path again: ")
            load_profile(again)
        else:
            print("Ok, bye.")
            exit()
    return userProfile, file_path


def list_menu():
    print("type 'L' to list the contents of the user specified directory.")
    print("type 'F' to list only files of the user specified directory.")
    print("type 'S' to list only files that match a given file name.")
    print("type 'E' to list only files that match a given file extension.")
    print("type 'R' to output directory content recursively.")
    print("type 'Q' to exit the program.")


def recursive_all(path):
    path = Path(path)
    # print all the files and directories recursively.
    for entry in path.iterdir():
        if entry.is_file():
            print(entry)
        elif entry.is_dir():
            print(entry)
            recursive_all(entry)


def list_out(path):
    myPath = Path(path)
    while True:
        list_menu()
        user_choice = input("Please enter your choice here: ")
        
        if user_choice == "L":
            for entry in myPath.iterdir():
                if entry.is_file():
                    print(entry)
            for entry in myPath.iterdir():
                if entry.is_dir():
                    print(entry)

        elif user_choice == "F":
            for entry in myPath.iterdir():
                if entry.is_file():
                    print(entry)
        
        elif user_choice == "S":
            specific_file = str(input("What is the specific name of the file? "))
            for entry in myPath.iterdir():
                entry_path = str(entry)
                if specific_file in entry_path:
                    print(entry)

        elif user_choice == "E":
            extension = input("What is the extension of the file? ")
            for entry in myPath.iterdir():
                if entry.suffix == "." + extension:
                    print(entry)
                
        elif user_choice == "R":
            recursive_all(path)

        elif user_choice == "Q":
            print()
            break

        else:
            print("the command is invalid.")


def delete_file(file_path):
    file_path = Path(file_path)
    if file_path.suffix != '.dsu':
        print("ERROR, it is not a dsu file.")
    if file_path.exists() and file_path.suffix == '.dsu':
        file_path.unlink()
        print(f"{file_path} DELETED")
    else:
        print("The file does not exist.")


def read_content(path):
    # read and output the content of dsu file.
    try:
        myPath = Path(path)
        # check if the file is a dsu file.
        if myPath.suffix != '.dsu' or (not myPath.exists()):
            raise FileNotFoundError("File not found or not a .dsu file")
        # check if the file is empty.
        elif myPath.stat().st_size == 0:
            print("The file is Empty.")
            return
        else:
            with myPath.open('r') as file:
                content = file.read().splitlines()
                non_empty_lines = [line for line in content if line.strip()]
                print('\n'.join(non_empty_lines))
    except FileNotFoundError as e:
        print("Error:", e)


def username_exists(Profile, username, password):
    userProfile = Profile()
    for profile in userProfile:
        if profile['username'] == username:
            if profile['password'] == password:
                return True  # Username exists and password matches
            else:
                return False  # Username exists but password doesn't match
        else:
            return True  # Username doesn't exist in the profiles
    

def check_int(post_id, max_int):
    try:
        id = int(post_id)
        assert(id >= 0)
        assert(id < max_int)
    except:
        return False
    return True


def transcluded(entry):
    if "@weather" in entry:
        zip = input("What is the zipcode? ")
        c = input("What is the Country code? ")
        weather = OpenWeather()
        weather.zip = zip
        weather.ccode = c.upper()
        weather.load_data()
        entry = weather.transclude(entry)
    if "@lastfm" in entry:
        artist = input("Who is the artist? ")
        pincode = "".join(artist.split()).lower()               
        lastfm = LastFM()
        lastfm.artist = pincode
        lastfm.load_data()
        entry = lastfm.transclude(entry) 
    return entry
    
def publishing():
    port = 3021
    server = str(input("Please enter your IP address: "))
    username = input("Please enter your username: ")
    password = input("Please enter your password: ")
    ask_bio = input("Do you want to enter a bio? (yes or no)")
    if ask_bio == "yes":
        bio = input("Please enter your bio: ")
        result = transcluded(bio)
    elif ask_bio == "no":
            print("ok.")
            bio = None
    else:
        print("Bio does not exist.")
        bio = None
    message = input("What do you want to post? ")
    new_msg = transcluded(message)
    if ds_client.send(server, port, username, password, new_msg):
        print(f"{username} posted successfully.")
        home_page()
    else:
        print("Failed to complete the operation.")
        home_page()
    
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
    print("type 'quit' to quit")
    ui_input = input("please type your choice here: ")
    return ui_input