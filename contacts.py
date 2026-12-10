import json
try:
    with open("contacts.json",encoding="utf-8") as f:
        contacts=json.load(f)
except FileNotFoundError:
    contacts=[]
     