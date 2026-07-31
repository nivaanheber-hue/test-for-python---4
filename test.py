class Book:
    def __init__(self,title, author):
        self.title=title
        self.author=author
        self.is_borrowed=False

    def borrow(self):
        if not self.is_borrowed:
            self.is_borrowed=True
            print(self.title,"has successesfully been borrowed!  :)")

        else:
            print(self.title,"is already borrowed!  :{")

    def return_book(self):
        if self.is_borrowed:
            self.is_borrowed=False
            print(self.title,"has been returned successfully!    :)")

        else:
            print(self.title,"was not borrowed!")

    def display(self):
        status="available" if not self.is_borrowed else "borrowed"
        print("title:",self.title)
        print("author:",self.author)
        print("status:",status)

obj1=Book("investigators:all tide up","by John Patrick Green")
obj2=Book("sherlock holmes","by sir Arthur Conan Doyle")
obj3=Book("harry potter and the philosopher's stone","by J.K Rowling")

print("library status")
obj1.display()
obj2.display()
obj3.display()

print("\n borrowing books")

obj1.borrow()
obj2.borrow()

print("borrowing book1 again")
obj1.borrow()

print("\n returning books")
obj1.return_book()
obj2.return_book()

print("trying to return a never borrowed book")

obj2.return_book()

print("\n final library status")

obj1.display()
obj2.display()
obj3.display()