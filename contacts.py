import json
try:
    with open("contacts.json",encoding="utf-8") as f:
        contacts=json.load(f)
except FileNotFoundError:
    contacts=[]
except json.decoder.JSONDecodeError:
    print("fayl korlanib ve ya bosdur")
    contacts=[]

ad = input("ad daxil edin:")
nomre = input("nomre daxil edin:")
contact = {"ad": ad, "nomre": nomre}
contacts.append(contact)

with open("contacts.json", "w", encoding="utf-8") as f:
    json.dump(contacts, f, ensure_ascii=False, indent=2)

print("saxxlandi")

while True
:
    print("1. yeni qeyd 2.goster 3. axtar 4. cixis")
    choice = input("secim edin: ")
    if choice == "1":
        ad = input("ad daxil edin:")
        nomre = input("nomre daxil edin:")
        contact = {"ad": ad, "nomre": nomre}
        contacts.append(contact)
        with open("contacts.json", "w", encoding="utf-8") as f:
            json.dump(contacts, f, ensure_ascii=False, indent=2)
        print("saxxlandi")
    elif choice == "2":
        for contact in contacts:
            print(f"Ad: {contact['ad']}, Nomre: {contact['nomre']}")
    elif choice == "3":
        search_term = input("axtarilacaq soz daxil edin:")
        found_contacts = [contact for contact in contacts if search_term.lower() in contact['ad'].lower() or search_term in contact['nomre']]
        if found_contacts:
            for contact in found_contacts:
                print(f"Ad: {contact['ad']}, Nomre: {contact['nomre']}")
        else:
            print("hec bir qeyd tapilmadi")
    elif choice == "4":
        break
    else:
        print("sehv secim"):