from datetime import datetime
while True:
    qeyd=input("qeyd ne etdiniz??:")
    vaxt=datetime.now()
    with open("diary.txt","a",encoding="utf-8") as f:
        f.write(f"{vaxt} {qeyd}\n")

while True:
    print("1. yeni qeyd 2.goster 3. soze qore axtar 4. cixis")
    choice = input("secim edin: ")
    if choice == "1":
        qeyd = input("qeyd ne etdiniz??: ")
        vaxt = datetime.now()
        with open("diary.txt", "a", encoding="utf-8") as f:
            f.write(f"{vaxt}    {qeyd}\n")
    elif choice == "2":
        with open("diary.txt", "r", encoding="utf-8") as f:
            print(f.read())
    elif choice == "3":
        with open("diary.txt", "r", encoding="utf-8") as f:
            for line in f:
                if search_term in line:
                    print(line)
    elif choice == "4":
        break
    else:
        print("sehv secim")