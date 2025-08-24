class Library:
    book_list=[]
    def __init__(self):
        pass
    @classmethod
    def entry_book(self,book):
        Library.book_list.append(book)
        # print(book.title,'entry done')

class Book:
    def __init__(self,title,author):
        self.book_id=len(Library.book_list)+101
        self.title=title
        self.author=author
        self.availability=True
        super().__init__()
    
    def borrow_book(self):
        if self.availability==True:
            print(self.title,'is now borrowed')
            self.availability=False
        else:
            print(self.title,'can not be borrowed')
    def return_book(self):
        self.availability=True
        print(self.title,' is returned')
    
    def view_book_info(self):
        if(self.availability==True):
            avail='Available'
        else:
            avail='Not Available'
        details=f'ID: {self.book_id}, Title: {self.title}, Author: {self.author}, Availability: {avail}'
        print(details)


python=Book('Python Programming','John Doe')
Library.entry_book(python)
# print(len(Library.book_list))
ds=Book('Data Science Essentials','Jane Smith')
Library.entry_book(ds)
# print(len(Library.book_list))
ml=Book('Machine Learning','Alan Turing')
Library.entry_book(ml)
# print(len(Library.book_list))
ai=Book('Artificial Intelligence','Marvin Minsky')
Library.entry_book(ai)
# print(len(Library.book_list))
dl=Book('Deep Learning', 'Yan Lecun')
Library.entry_book(dl)
# print(len(Library.book_list))
nlp=Book('Natural Language Processing','Christopher Manning')
Library.entry_book(nlp)
# print(len(Library.book_list))
stat=Book('Statistics for Data Science', 'David C Hsu')
Library.entry_book(stat)
# print(len(Library.book_list))
da=Book('Python for Data Analysis','Wes McKinney')
Library.entry_book(da)
# print(len(Library.book_list))

# print(da.book_id)

while True:
    print("""----------Welcome to the Library-------------
            1.View All Books
            2.Borrow Book
            3.Return Book 
            4.Exit """)
    op=int(input('Enter your choice: '))

    if op==1:
        for book in Library.book_list:
            if(book.availability==True):
                avail='Available'
            else:
                avail='Not Available'
            details=f'ID: {book.book_id}, Title: {book.title}, Author: {book.author},Availability: {avail}'
            print(details)
    elif op==2:
        nm=int(input('Enter book Id to borrow: '))
        flag=0
        for book in Library.book_list:
            if book.book_id==nm:
                flag=1
                if(book.availability==True):
                    book.borrow_book()
                else:
                    print('This book is already borrowed')
        if flag==0:
            print('Invalid Id.')
    elif op==3:
        nm=int(input('Enter book Id to return: '))
        flagRet=0
        for book in Library.book_list:
            if book.book_id==nm:
                flagRet=1
                if(book.availability==False):
                    book.return_book()
                else:
                    print('Id: ',book.book_id,' book is not even borrowed')
        if flagRet==0:
            print('Invalid Id.')
    elif op==4:
        break
















# for book in Library.book_list:
#     if(book.availability==True):
#         avail='Available'
#     else:
#         avail='Not Available'
#     details=f'ID: {book.book_id}, Title: {book.title}, Author: {book.author},Availability: {avail}'
#     print(details)


            
