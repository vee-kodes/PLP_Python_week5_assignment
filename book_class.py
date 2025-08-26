# Assignment 1: Design Your Own Class! 🏗️
    # 1. Create a class representing anything you like (a Smartphone, Book, or even a Superhero!).
    # 2. Add attributes and methods to bring the class to life!
    # 3. Use constructors to initialize each object with unique values.

class Book:
    def __init__(self, title, author, genre):   #constructor
        self.title = title  #class atrribute
        self.author = author    #class atrribute
        self.genre = genre  #class atrribute
    
    def get_details(self):
        return f"Book: {self.title} - {self.genre}"

    def read(self): #class method
        return f"I have read '{self.title}' by {self.author}, a {self.genre} book."

#Test the code
b1 = Book('The 5AM Club', 'Robin Sharma', 'Personal Development') #class object
print(b1.get_details())
print(b1.read())
print() #adds an empty line for spacing


# 4. Add an inheritance layer to explore polymorphism or encapsulation.
class Novel(Book):
    def get_details(self):
        return f"Novel: {self.title} - {self.genre} masterpiece"

    def read(self):
        return f"'{self.title}' by {self.author}, has such a fascinating story."
    

class Atlas(Book):
    def get_details(self):
        return f"Atlas: {self.title} - {self.genre} reference"

    def read(self):
        return f"They studied geographical features in '{self.title}' by {self.author}."

    
books = [
    Novel('To Kill a Mockingbird', 'Harper Lee', 'Classic Fiction'),
    Atlas('World Atlas', 'National Geographic', 'Global Geography')]

# Demonstrate polymorphism
for book in books:
    print(book.get_details())
    print(book.read())
    print()
    
