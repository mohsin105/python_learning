# Show details of all books 
if(book.availability==True):
                avail='Available'
            else:
                avail='Not Available'
            details=f'ID: {book.book_id}, Title: {book.title}, Author: {book.author},Availability: {avail}'
            print(details)


#borrowing option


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


#returning book code 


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