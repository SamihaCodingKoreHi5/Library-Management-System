# 📚 Library Management System

A feature-rich Library Management System built with Python using Object-Oriented Programming (OOP), JSON storage, and file handling.

This application allows users to manage books, track borrowing and returning activities, search books, and maintain borrowing history through a simple command-line interface.

---

## ✨ Features

✅ Add New Books

✅ View All Books

✅ Search Books by Title

✅ Remove Books

✅ Borrow Books

✅ Return Books

✅ Borrow & Return History Tracking

✅ Persistent JSON Data Storage

✅ Object-Oriented Programming (OOP)

---

## 🛠️ Technologies Used

- Python
- JSON
- Datetime Module
- File Handling
- OOP (Classes & Objects)

---

## 📂 Project Structure

```text
Library-Management-System/
│
├── app.py
├── library.json
├── borrow_history.json
└── README.md
```

---

## 🚀 Getting Started

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/Library-Management-System.git
```

### 2️⃣ Navigate to the Project Folder

```bash
cd Library-Management-System
```

### 3️⃣ Run the Application

```bash
python app.py
```

---

## 📖 How to Use

After running the program, the following menu will appear:

```text
===== LIBRARY MANAGEMENT SYSTEM =====

1. Add Book
2. View Books
3. Search Book
4. Remove Book
5. Borrow Book
6. Return Book
7. View Borrow History
8. Exit
```

### ➕ Add a Book

Choose:

```text
1
```

Then enter:

```text
Book Title
Author Name
Book ID
```

The book will be saved automatically.

---

### 📚 View All Books

Choose:

```text
2
```

Displays all available and borrowed books.

---

### 🔍 Search for a Book

Choose:

```text
3
```

Enter a book title to find matching books.

---

### ❌ Remove a Book

Choose:

```text
4
```

Enter the Book ID to remove it from the library.

---

### 📥 Borrow a Book

Choose:

```text
5
```

Enter:

```text
Book ID
Borrower Name
```

The book status will be changed to Borrowed.

---

### 📤 Return a Book

Choose:

```text
6
```

Enter:

```text
Book ID
Borrower Name
```

The book status will be changed back to Available.

---

### 📜 View Borrow History

Choose:

```text
7
```

Displays all borrowing and returning records with timestamps.

---

### 🚪 Exit the Program

Choose:

```text
8
```

Closes the application.

---

## 🎯 Learning Outcomes

This project demonstrates:

- Object-Oriented Programming (OOP)
- Python Classes and Objects
- File Handling
- JSON Data Storage
- CRUD Operations
- Basic Data Persistence
- Command-Line Application Development

---

## 🔮 Future Improvements

- Due Date Management
- Fine Calculation System
- User Authentication
- GUI Version using Tkinter
- Database Integration (MySQL/PostgreSQL)
- Web Version using Flask or Django

---

## 👨‍💻 Author

Developed by Samiha Fatima

If you found this project useful, consider giving it a ⭐ on GitHub.
