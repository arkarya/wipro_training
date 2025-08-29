from flask import Flask, render_template, request

app = Flask(__name__)

books=[]

def find_book(isbn):
    return next((book for book in books if book['isbn']==isbn),None)


@app.route('/')
def home():
    return render_template('login.html')

@app.route('/login')
def login():
    if request.method=='POST':
        username = request.form.get('username')
        password = request.form.get('password')
        print(username, password)
        if username == "admin" and password == "admin":
            return render_template('home.html')
        else:
            return render_template('login.html')

@app.route('/home')
def homepage():
    return render_template('home.html')

@app.route('/display')
def display():
    if not len(books):
        message = "No books are available at this moment"
        return render_template('message.html', message=message)
    else:
        return render_template('display.html', books=books)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        isbn = request.form.get('isbn')
        name = request.form.get('name')
        publisher = request.form.get('publisher')
        price = request.form.get('price')

        book = {
            "isbn" : isbn,
            "name" : name,
            "publisher" : publisher,
            "price" : price
        }
        books.append(book)
        return render_template('display.html', books=books)
    else:
        return render_template('add.html')

@app.route('/search')
def search():
    isbn = request.args.get('isbn')
    book = find_book(isbn)
    if not book:
        message = "Book is not available."
        return render_template('message.html', message=message)
    else:
        return render_template('search.html', book=book)

@app.route('/delete', methods=['DELETE'])
def delete():
    isbn = request.forms.get('isbn')
    book = find_book(isbn)
    if not book:
        message = "Book is not available."
        return render_template('message.html', message=message)
    else:
        books.remove(book)
        message = "Book has been deleted successfully."
        return render_template('message.html', message=message)
    

@app.route('/update', methods=['PUT'])
def update():
    isbn = request.form.get('isbn')
    name = request.form.get('name')
    publisher = request.form.get('publisher')
    price = request.form.get('price')
    book = find_book(isbn)
    book.name = name
    book.publisher = publisher
    book.price = price



if __name__ == '__main__':
    app.run(debug=True)