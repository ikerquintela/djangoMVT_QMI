from django.shortcuts import render

def list(request):
    context={
        'book1':{
            'id':1,
            'title':'The Great Gatsby',
            'year':1925,
            'author':'F. Scott Fitzgerald',
            'genre':'Novel',
            'isbn':'978-0743273565',
            'is_available':True,
        },
        'book2':{
            'id':2,
            'title':'1984',
            'year':1949,
            'author':'George Orwell',
            'genre':'Dystopian',
            'isbn':'978-0451524935',
            'is_available':True,
        },
    }
    books = {'books':context}
    return render(request,'list_catalog.html', books)