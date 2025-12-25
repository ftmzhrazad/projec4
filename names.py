names = ["John", "Oscar", "Jacob"]

file = open("names.txt", "w")

for name in names:
    file.write(name + "\n")

file.close()
