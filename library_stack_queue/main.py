"""
Library Management System using Stack and Queue
Author: Your Name
Repo: Library-Management-System-Stack-Queue
"""

from collections import deque

# ----------------------------
# Stack (for Recently Returned Books)
# ----------------------------
class Stack:
    def __init__(self):
        self.stack = []

    def push(self, item):
        self.stack.append(item)

    def pop(self):
        if not self.is_empty():
            return self.stack.pop()
        return None

    def peek(self):
        if not self.is_empty():
            return self.stack[-1]
        return None

    def is_empty(self):
        return len(self.stack) == 0

    def display(self):
        # Return books in top->bottom order
        return list(reversed(self.stack))


# ----------------------------
# Queue (for Borrow Requests)
# ----------------------------
class Queue:
    def __init__(self):
        self.queue = deque()

    def enqueue(self, item):
        self.queue.append(item)

    def dequeue(self):
        if not self.is_empty():
            return self.queue.popleft()
        return None

    def peek(self):
        if not self.is_empty():
            return self.queue[0]
        return None

    def is_empty(self):
        return len(self.queue) == 0

    def display(self):
        return list(self.queue)


# ----------------------------
# Library Management System
# ----------------------------
class Library:
    def __init__(self):
        self.books = {}   # {id: title}
        self.borrow_requests = Queue()
        self.recent_returns = Stack()

    def add_book(self, book_id, title):
        if book_id not in self.books:
            self.books[book_id] = title
            print(f"✅ Book '{title}' added successfully.")
        else:
            print("⚠️ Book ID already exists.")

    def show_books(self):
        if not self.books:
            print("📚 No books available in the library.")
        else:
            print("\nAvailable Books:")
            for book_id, title in self.books.items():
                print(f"  {book_id}: {title}")

    def request_book(self, book_id):
        if book_id in self.books:
            self.borrow_requests.enqueue(book_id)
            print(f"📖 Borrow request placed for '{self.books[book_id]}'.")
        else:
            print("⚠️ Book ID not found.")

    def process_request(self):
        if not self.borrow_requests.is_empty():
            book_id = self.borrow_requests.dequeue()
            title = self.books.pop(book_id, None)
            if title:
                print(f"✅ Borrow request processed. '{title}' borrowed.")
            else:
                print("⚠️ Book not available.")
        else:
            print("📭 No borrow requests in queue.")

    def return_book(self, book_id, title):
        self.books[book_id] = title
        self.recent_returns.push(title)
        print(f"🔄 Book '{title}' returned successfully.")

    def show_recent_returns(self):
        returned = self.recent_returns.display()
        if returned:
            print("\nRecently Returned Books (Top -> Bottom):")
            for book in returned:
                print(f"  {book}")
        else:
            print("📦 No recent returns.")


# ----------------------------
# Demo Menu
# ----------------------------
def main():
    library = Library()

    while True:
        print("\n====== Library Management System ======")
        print("1. Add Book")
        print("2. Show Books")
        print("3. Request Book")
        print("4. Process Borrow Request")
        print("5. Return Book")
        print("6. Show Recently Returned Books")
        print("7. Exit")

        choice = input("Enter choice: ").strip()

        if choice == '1':
            book_id = input("Enter Book ID: ").strip()
            title = input("Enter Book Title: ").strip()
            library.add_book(book_id, title)

        elif choice == '2':
            library.show_books()

        elif choice == '3':
            book_id = input("Enter Book ID to request: ").strip()
            library.request_book(book_id)

        elif choice == '4':
            library.process_request()

        elif choice == '5':
            book_id = input("Enter Book ID to return: ").strip()
            title = input("Enter Book Title: ").strip()
            library.return_book(book_id, title)

        elif choice == '6':
            library.show_recent_returns()

        elif choice == '7':
            print("👋 Exiting Library System. Goodbye!")
            break

        else:
            print("⚠️ Invalid choice. Try again.")


if __name__ == "__main__":
    main()
