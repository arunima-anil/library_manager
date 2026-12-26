"""Demo of the campus library program."""

from models import DVD, Book, LibraryItem, Magazine, Member

book = Book("Python 101", 1, "A. Rao")
magazine = Magazine("Science Today", 2, 42)
dvd = DVD("Inception", 3, 148)
extra_book = Book("Data Structures", 4, "S. Iyer")

alice = Member("Alice", 101)
bob = Member("Bob", 102, max_items=1)

# 1. Borrowing with error handling
print("=== 1. Borrowing ===")
try:
    alice.borrow(book)
    print("Alice borrowed:", book.describe())
    bob.borrow(book)  # should fail: already borrowed
except ValueError as e:
    print("Could not borrow:", e)

try:
    alice.borrow(book)  # should fail: same item twice
except ValueError as e:
    print("Could not borrow:", e)

# 2. Borrow limit and returning something not borrowed
print("\n=== 2. Borrow limit and returns ===")
try:
    bob.borrow(magazine)
    print("Bob borrowed:", magazine.describe())
    bob.borrow(dvd)  # should fail: Bob's limit is 1
except ValueError as e:
    print("Could not borrow:", e)

try:
    alice.borrow(dvd)
    print("Alice borrowed:", dvd.describe())
    alice.borrow(extra_book)
    print("Alice borrowed:", extra_book.describe())
    alice.borrow(Magazine("Tech Weekly", 5, 7))  # should fail: 4th item
except ValueError as e:
    print("Could not borrow:", e)

try:
    bob.return_item(dvd)  # should fail: Bob does not have it
except ValueError as e:
    print("Could not return:", e)

print("Alice has:", alice.borrowed_titles())
print("Bob has:", bob.borrowed_titles())

try:
    fee = alice.return_item(book, days_late=3)
    print(f"Alice returned {book.title} 3 days late. Fee: Rs {fee}")
    fee = bob.return_item(magazine)
    print(f"Bob returned {magazine.title} on time. Fee: Rs {fee}")
except ValueError as e:
    print("Could not return:", e)

print("Alice has:", alice.borrowed_titles())
print("Bob has:", bob.borrowed_titles())
print(f"Is {book.title} available?", book.is_available())

# 3. Polymorphism: one loop, no type checks
print("\n=== 3. Late fees ===")
items = [book, magazine, dvd]
for item in items:
    print(item.describe(), "-> late fee for 3 days: Rs", item.late_fee(3))

# 4. Class attribute shared by all objects
print("\n=== 4. Class attribute ===")
print("Total items created:", LibraryItem.total_items)

# 5. Encapsulation and abstraction
print("\n=== 5. Encapsulation and abstraction ===")
try:
    print(book.__available)
except AttributeError as e:
    print("AttributeError:", e)
print("Read through the method instead:", book.is_available())

try:
    LibraryItem("x", 1)
except TypeError as e:
    print("TypeError:", e)
