bad_words=[]
with open("bad_words.txt", "r") as f:
    for line in f:
        bad_words.append(line.strip())
        word=line.strip()
        if word !="":
            bad_words.append(word)

message=[]
with open("message.txt", "r") as f:
    text=f.read()
count = 0
for word in bad_words:
    count += text.lower().count(word.lower())
    text=text.lower().replace(word.lower(), "*" * len(word))


    with open("message.txt", "w") as f:
        f.write(text)

print("Replace olunan sozlerin sayi:", count)