
# Library Mini System

A lightweight Flask-based library management system with user authentication, book borrowing/returning, and admin dashboard functionality.

## Overview

The Library Mini System is a web application that allows users to manage a library's book inventory. It features user authentication with role-based access control (student/admin), book borrowing and returning functionality with due date tracking, and an admin dashboard for system monitoring.

## Features

### User Management
- **User Registration & Login** - Secure authentication with hashed passwords
- **Role-Based Access Control** - Admin and Student roles
- **Session Management** - Persistent user sessions

### Book Management
- **Book Inventory** - Add and manage books with title, author, and quantity
- **Search Functionality** - Search books by title
- **Inventory Tracking** - Real-time quantity updates

### Borrowing System
- **Borrow Books** - Students can borrow books with automatic 7-day due dates
- **Return Books** - Track returned books and update inventory
- **Borrow History** - View personal borrowing records with due dates

### Admin Dashboard
- **System Statistics** - View total users, books, and borrowed items
- **Borrowing Records** - Monitor all active borrows with due dates
- **User Management** - Track all registered users

## Tech Stack

- **Backend Framework**: Flask (Python)
- **Database**: SQLite
- **Security**: Werkzeug (password hashing)
- **Frontend**: Jinja2 templates with HTML
- **Containerization**: Docker & Docker Compose

## Prerequisites

- Python 3.7+
- Docker (optional)
- pip (Python package manager)

## Installation

### Local Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Vimuktha-coder/library-mini-system.git
   cd library-mini-system
   ```

2. **Install dependencies:**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   python app.py
   ```

4. **Access the application:**
   Open your browser and navigate to `http://localhost:5000`

### Docker Setup

1. **Build and run with Docker Compose:**
   ```bash
   docker-compose up --build
   ```

2. **Access the application:**
   Open your browser and navigate to `http://localhost:5000`

## Project Structure

```
library-mini-system/
├── backend/
│   ├── app.py                 # Main Flask application
│   ├── db.py                  # Database configuration
│   ├── library.db             # SQLite database
│   ├── requirements.txt        # Python dependencies
│   ├── Dockerfile             # Docker configuration
│   ├── .env                   # Environment variables
│   ├── static/                # Static files (CSS, JS, images)
│   └── templates/             # HTML templates
├── docker-compose.yml          # Docker Compose configuration
└── README.md                   # This file
```

## Database Schema

### Users Table
- `id` - Primary key
- `username` - Unique username
- `password` - Hashed password
- `role` - User role (admin/student)

### Books Table
- `id` - Primary key
- `title` - Book title
- `author` - Author name
- `quantity` - Available copies

### Borrowed Books Table
- `id` - Primary key
- `user_id` - Reference to user
- `book_id` - Reference to book
- `borrow_date` - Date borrowed
- `due_date` - Return due date (7 days from borrow)
- `returned` - Status flag (0=borrowed, 1=returned)

## Usage

### For Students

1. **Register** - Create a new account
2. **Login** - Sign in with credentials
3. **Browse Books** - View available books on the home page
4. **Search** - Use the search feature to find specific books
5. **Borrow** - Click "Borrow" to check out a book
6. **View My Books** - Check your borrowed books and due dates
7. **Return** - Return books from the "My Books" page

### For Admins

1. **Admin Registration** - Register with username "admin"
2. **Admin Dashboard** - Access `/admin` to view:
   - Total users in system
   - Total books in inventory
   - Currently borrowed books
   - Detailed borrowing records with due dates

## Dependencies

- `flask` - Web framework
- `flask-cors` - CORS support
- `supabase` - Backend as a service (optional)
- `python-dotenv` - Environment variable management
- `Werkzeug` - Password hashing and security utilities

## Environment Variables

Create a `.env` file in the `backend` directory:

```
FLASK_ENV=development
DATABASE_URL=sqlite:///library.db
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET/POST | `/` | Home page with book listing |
| GET/POST | `/register` | User registration |
| GET/POST | `/login` | User login |
| GET | `/logout` | User logout |
| GET | `/borrow/<book_id>` | Borrow a book |
| GET | `/return/<borrow_id>` | Return a borrowed book |
| GET | `/mybooks` | View user's borrowed books |
| GET | `/admin` | Admin dashboard (admin only) |

## Security Considerations

- Passwords are hashed using Werkzeug's `generate_password_hash()`
- Session-based authentication for user tracking
- Role-based access control for admin features
- SQL parameters to prevent injection

## Future Enhancements

- User email verification
- Fine calculation for overdue books
- Book ratings and reviews
- Export reports functionality
- Advanced search filters
- Database migration to PostgreSQL

## Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues.

## Author

**Vimuktha-coder**

## License

This project is open source and available under the MIT License.

## Support

For issues, questions, or suggestions, please open an issue on GitHub.
