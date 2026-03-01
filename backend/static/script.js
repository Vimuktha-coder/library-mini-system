// Load Books
async function loadBooks() {
    const res = await fetch("/books");
    const books = await res.json();

    const list = document.getElementById("bookList");
    list.innerHTML = "";

    books.forEach(book => {
        const div = document.createElement("div");
        div.className = "book-card";

        div.innerHTML = `
            <h3>${book.title}</h3>
            <p>Author: ${book.author}</p>
            <p>Quantity: ${book.quantity}</p>
            <input type="number" id="qty-${book.id}" placeholder="New Qty">
            <button onclick="updateBook(${book.id})">Update</button>
            <button onclick="deleteBook(${book.id})">Delete</button>
        `;

        list.appendChild(div);
    });
}

// Add Book
document.getElementById("bookForm")
.addEventListener("submit", async (e) => {

    e.preventDefault();

    const title = document.getElementById("title").value;
    const author = document.getElementById("author").value;
    const quantity = document.getElementById("quantity").value;

    await fetch("/add-book", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ title, author, quantity })
    });

    document.getElementById("bookForm").reset();
    loadBooks();
});

// Delete Book
async function deleteBook(id) {
    await fetch(`/delete-book/${id}`, {
        method: "DELETE"
    });
    loadBooks();
}

// Update Book
async function updateBook(id) {
    const newQty = document.getElementById(`qty-${id}`).value;

    await fetch(`/update-book/${id}`, {
        method: "PUT",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ quantity: newQty })
    });

    loadBooks();
}

loadBooks();