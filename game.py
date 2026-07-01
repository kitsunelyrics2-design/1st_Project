lst = ["bottle", "shoe", "stick", "bag", "paper", "trout", "dolphin", "shark", "clownfish", "eel"]

garbage = []

for element in lst[:]:   # Iterate over a copy of the list
    if element == "bottle" or element == "shoe" or element == "stick" or element == "bag" or element == "paper":
        garbage.append(element)
        lst.remove(element)

print("Garbage:", garbage)
print("Remaining:", lst)