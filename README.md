# Library Management System — Stack & Queue (Python)

A simple, **console-based Library Management System** demonstrating the use of **Stack (LIFO)** and **Queue (FIFO)** data structures in Python.

Perfect for learning data structures and adding a clean, small project to your resume/GitHub.

## 🔧 Features
- **Stack** for *recently returned books* (LIFO).
- **Queue** for *borrow requests* (FIFO).
- **Dictionary** for constant-time book lookup.
- Clear **menu-driven** UI.

## 🗂 Project Structure
```
Library-Management-System-Stack-Queue/
├─ library_stack_queue/
│  ├─ __init__.py
│  └─ main.py
├─ .gitignore
├─ LICENSE
├─ README.md
└─ requirements.txt
```

## ▶️ Run Locally
```bash
# 1) (optional) create venv
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# 2) Install dependencies (none required, standard library only)
pip install -r requirements.txt

# 3) Run
python -m library_stack_queue.main
```

## 📝 Example Usage
```
====== Library Management System ======
1. Add Book
2. Show Books
3. Request Book
4. Process Borrow Request
5. Return Book
6. Show Recently Returned Books
7. Exit
```

## 📚 Data Structures
- `Stack` keeps last returned books on top.
- `Queue` ensures first borrow request gets served first.

## 📄 License
This project is MIT licensed. Feel free to fork and enhance!
