class Library:
    book_list=[]
    @classmethod
    def entry_book(self,book_name):
        Library.book_list.append(book_name)
        print('entry done')

class Book:
    def __init__(self):
        pass

bangla=Book()
Library.entry_book(bangla)