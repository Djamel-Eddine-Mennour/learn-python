co = 1
with open("notes.txt", encoding="utf-8") as file:
    text = file.read()
    co = co + 1
print(co)