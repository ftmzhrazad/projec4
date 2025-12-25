with open("books.txt", "r", encoding="utf-8") as file:
    for line in file:
        title = line.strip()  
        if title:
            code = f"{title[0]}{len(title)}"
            print(code)
