class Library:
    def __init__(self, booksavailable):
        self.booksavailable = booksavailable

    def displayavailablebooks(self):
        print("\nThe books currently available are:")
        for book in self.booksavailable:
            print(" -", book)

    def lendbook(self, requestedbook):
        if requestedbook in self.booksavailable:
            print(f'You have borrowed the book: "{requestedbook}"')
            self.booksavailable.remove(requestedbook)
        else:
            print(f'Sorry, the book "{requestedbook}" is not available.')

    def addbook(self, returnedbook):
        print(f'Thank you for returning "{returnedbook}".')
        self.booksavailable.append(returnedbook)


class Customer:
    def requestbook(self):
        book = input("Enter the name of the book you want to borrow: ")
        return book

    def returnbook(self):
        book = input("Enter the name of the book you want to return: ")
        return book


library = Library(['I Wish', 'I Can', 'I Will', 'I Have', 'I Had'])
customer = Customer()

while True:
    print("\n===== Library Menu =====")
    print("1. View available books")
    print("2. Borrow a book")
    print("3. Return a book")
    print("4. Quit")

    usrchoice = int(input("Enter your choice: "))

    if usrchoice == 1:
        library.displayavailablebooks()
    elif usrchoice == 2:
        requested_book = customer.requestbook()
        library.lendbook(requested_book)
    elif usrchoice == 3:
        returned_book = customer.returnbook()
        library.addbook(returned_book)
    elif usrchoice == 4:
        print("Thank you for visiting the library. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")
