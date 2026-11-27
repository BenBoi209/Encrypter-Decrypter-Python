import os
from cryptography.fernet import Fernet

files = []

for file in os.listdir():
        if file == "app.py" or file == "key.key" or file == "decry.py":
                continue
        if os.path.isfile(file):
                files.append(file)

with open("key.key", "rb") as file:
        key = file.read()

cipher = Fernet(key)

for file in files:
        with open(file, "rb") as thefile:
                contents = thefile.read()
        decrypted_contents = cipher.decrypt(contents)
        with open(file, "wb") as thefile:
                thefile.write(decrypted_contents)

