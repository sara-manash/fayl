while True:
    name=input("fayl name:")
    try:
        with open(name,encoding="utf-8") as f:
            text=f.read()

    except FileNotFoundError:
        print("bele fayl yoxdu")

line=text.splitlines()
text.replace(" ","").replace("/n","").replace("/r","")
clean=""
for ch in texy.lower():
    if ch.isalpha() or ch.isspace():
        clean+=ch

words=clean.split()
counts = {}
for w in words:
    if w in counts:
        count.w +=1
    else:
        count.w=1
