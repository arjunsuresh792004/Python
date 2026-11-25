
class Publisher:

    def __init__(self, name):
        self.name = name

    def display(self):
        print("Publisher:", self.name)


class Python(Publisher):

    def __init__(self, name, title, author, price, no_of_pages):
        super().__init__(name)
        self.title = title
        self.author = author
        self.price = price
        self.no_of_pages = no_of_pages
        
    def display(self):
        super().display()
        print("Title:", self.title)
        print("Author:", self.author)
        print("Price:", self.price)
        print("Number of pages:", self.no_of_pages)

p = Python("ABC Publications", "Python Programming",
           "Guido van Rossum", 450, 300)

p.display()
