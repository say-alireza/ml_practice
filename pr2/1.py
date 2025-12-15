class Book : 
    def __init__(self,name,year,author,page):
        self.name = name
        self.year = year 
        self.author = author
        self.page = page
    def discroption(self):
        print(f"hey the book you have been reading is called {self.name} and also the year it has been published is {self.year} and the authors name is {self.author} and it has{self.page} pages")
    def IsLong(self):
        if self.page > 300 :
            return True
        else :
            return False
obj = Book("you cant heart me",2020,"David Goggins",400)
print(obj.IsLong())