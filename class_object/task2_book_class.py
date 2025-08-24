class Library:
    book_list=[]
    def __init__(self):
        pass
    @classmethod
    def entry_book(self,book):
        Library.book_list.append(book)
        print('book is appended')

class Book(Library):
    def __init__(self,id,title,author):
        self.book_id=id
        self.title=title
        self.author=author
        self.availability=True
        super().__init__()

bangla=Book(101,'Amar bangla boi', 'nctb')
Book.entry_book(bangla)