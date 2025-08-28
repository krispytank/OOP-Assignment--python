# assignment one
# create a base class

class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

# encapsulation
class oldBook(Book):
    def __init__(self):
        self.__year = 1950

    def getYear(self):
        if self.__year < 1950:
            return "This is an old book"
        else:
            return "This is not an old book"
        
   
# create objects with uniques attributes
book1 = Book("The Great Gatsby", "F. Scott Fitzgerald", 1925)
book2 = Book("To Kill a Mockingbird", "Harper Lee", 1960)
book3 = Book("1984", "George Orwell", 1949)

# print the attributes of each book
print(book1.title, book1.author, book1.year)
print(book2.title, book2.author, book2.year)
print(book3.title, book3.author, book3.year)    

