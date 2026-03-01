from flask import Flask, render_template, request, redirect, session
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timedelta

app = Flask(__name__)
app.secret_key = "supersecretkey"

# -------------------- DATABASE --------------------
def init_db():
    conn = sqlite3.connect('library.db')
    c = conn.cursor()

    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT,
        role TEXT DEFAULT 'student'
        )
    ''')

    c.execute('''
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            author TEXT,
            quantity INTEGER
        )
    ''')

    c.execute('''
        CREATE TABLE IF NOT EXISTS borrowed_books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            book_id INTEGER,
            borrow_date TEXT,
            due_date TEXT,
            returned INTEGER DEFAULT 0
        )
    ''')

    conn.commit()
    conn.close()

init_db()

# -------------------- REGISTER --------------------
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = generate_password_hash(request.form['password'])

        conn = sqlite3.connect('library.db')
        c = conn.cursor()

        try:
            c.execute("INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
                        (username, password, 'admin' if username == 'admin' else 'student'))
            conn.commit()
        except:
            conn.close()
            return render_template("register.html", error="Username already exists")

        conn.close()
        return redirect('/login')

    return render_template("register.html")

# -------------------- LOGIN --------------------
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = sqlite3.connect('library.db')
        c = conn.cursor()
        c.execute("SELECT * FROM users WHERE username=?", (username,))
        user = c.fetchone()
        conn.close()

        if user and check_password_hash(user[2], password):
            session['user'] = user[1]
            return redirect('/')
        else:
            return render_template("login.html", error="Invalid Credentials")

    return render_template("login.html")

# -------------------- LOGOUT --------------------
@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect('/login')

# -------------------- HOME --------------------
@app.route('/', methods=['GET', 'POST'])
def home():

    if 'user' not in session:
        return redirect('/login')

    conn = sqlite3.connect('library.db')
    c = conn.cursor()

    if request.method == 'POST':
        title = request.form['title']
        author = request.form['author']
        quantity = int(request.form['quantity'])
        c.execute("INSERT INTO books (title, author, quantity) VALUES (?, ?, ?)",
                  (title, author, quantity))
        conn.commit()
        conn.close()
        return redirect('/')

    search = request.args.get('search')

    if search:
        c.execute("SELECT * FROM books WHERE title LIKE ?", ('%' + search + '%',))
    else:
        c.execute("SELECT * FROM books")

    books = c.fetchall()

    c.execute("SELECT COUNT(*) FROM books")
    total_books = c.fetchone()[0]

    c.execute("SELECT SUM(quantity) FROM books")
    total_quantity = c.fetchone()[0] or 0

    conn.close()

    return render_template("index.html",
                           books=books,
                           total_books=total_books,
                           total_quantity=total_quantity,
                           user=session['user'])

# -------------------- BORROW --------------------
@app.route('/borrow/<int:book_id>')
def borrow(book_id):

    if 'user' not in session:
        return redirect('/login')

    conn = sqlite3.connect('library.db')
    c = conn.cursor()

    c.execute("SELECT id FROM users WHERE username=?", (session['user'],))
    user_id = c.fetchone()[0]

    c.execute("SELECT quantity FROM books WHERE id=?", (book_id,))
    book = c.fetchone()

    if book and book[0] > 0:

        borrow_date = datetime.now()
        due_date = borrow_date + timedelta(days=7)

        c.execute("""
            INSERT INTO borrowed_books (user_id, book_id, borrow_date, due_date)
            VALUES (?, ?, ?, ?)
        """, (user_id, book_id, borrow_date, due_date))

        c.execute("UPDATE books SET quantity = quantity - 1 WHERE id=?", (book_id,))
        conn.commit()

    conn.close()
    return redirect('/')

# -------------------- RETURN --------------------
@app.route('/return/<int:borrow_id>')
def return_book(borrow_id):

    conn = sqlite3.connect('library.db')
    c = conn.cursor()

    c.execute("UPDATE borrowed_books SET returned=1 WHERE id=?", (borrow_id,))

    c.execute("""
        UPDATE books 
        SET quantity = quantity + 1 
        WHERE id = (
            SELECT book_id FROM borrowed_books WHERE id=?
        )
    """, (borrow_id,))

    conn.commit()
    conn.close()
    return redirect('/mybooks')

# -------------------- MY BOOKS --------------------
@app.route('/mybooks')
def mybooks():

    if 'user' not in session:
        return redirect('/login')

    conn = sqlite3.connect('library.db')
    c = conn.cursor()

    c.execute("SELECT id FROM users WHERE username=?", (session['user'],))
    user_id = c.fetchone()[0]

    c.execute("""
        SELECT borrowed_books.id, books.title,
               borrowed_books.borrow_date,
               borrowed_books.due_date,
               borrowed_books.returned
        FROM borrowed_books
        JOIN books ON books.id = borrowed_books.book_id
        WHERE borrowed_books.user_id=?
    """, (user_id,))

    records = c.fetchall()
    conn.close()

    return render_template("mybooks.html", records=records)

@app.route('/admin')
def admin_dashboard():

    if 'user' not in session:
        return redirect('/login')

    conn = sqlite3.connect('library.db')
    c = conn.cursor()

    # Check role
    c.execute("SELECT role FROM users WHERE username=?", (session['user'],))
    role = c.fetchone()[0]

    if role != 'admin':
        conn.close()
        return "Access Denied"

    # Stats
    c.execute("SELECT COUNT(*) FROM users")
    total_users = c.fetchone()[0]

    c.execute("SELECT COUNT(*) FROM books")
    total_books = c.fetchone()[0]

    c.execute("SELECT COUNT(*) FROM borrowed_books WHERE returned=0")
    borrowed = c.fetchone()[0]

    c.execute("""
        SELECT books.title, users.username, borrowed_books.due_date
        FROM borrowed_books
        JOIN books ON books.id = borrowed_books.book_id
        JOIN users ON users.id = borrowed_books.user_id
        WHERE borrowed_books.returned=0
    """)
    records = c.fetchall()

    conn.close()

    return render_template("admin.html",
                           total_users=total_users,
                           total_books=total_books,
                           borrowed=borrowed,
                           records=records)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)