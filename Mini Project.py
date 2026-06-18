# Library Management System
book = []
while True:
    print("\n1.Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4.Exit")
    choice = input("Enter your choice:")
    if choice == "1":
        book = input("Enter book name:")
        book.append(book)
        print("Book added successfully!")
    elif choice == "2":
        print("\nAvailable Book:")
        for book in book:
            print(book)
    elif choice == "3":
        search = input("Enter book name to search:")
        if search in book:
            print("Book Found!")
        else:
            print("Book Not Found!")
    elif choice == "4":
            print("Thank You!")
            break
    else:
         print("Invalid Choice")
