
from Models.book import Books
from Models.member import Members, NormalMember, ProMember


class LibraryManager:

    def __init__(self, name):

        self.name = name
        self.books = []
        self.members = []

    # Add a new book
    def add_book(self, title, author, year, copies):

        if not title or not author:
            return "Please enter book title and author."

        if copies <= 0:
            return "Copies must be greater than zero."

        existing_book = self.find_book(title)

        if existing_book:

            if (existing_book.author == author and
                    existing_book.publication_year == year):

                existing_book.total_copies += copies
                existing_book.available_copies += copies

                Books.total_copies += copies

                return f"{copies} copies added to {title}."

            return "Book already exists with different information."

        book = Books(title, author, year)

        book.total_copies = copies
        book.available_copies = copies

        self.books.append(book)

        Books.total_books += 1
        Books.total_copies += copies

        return f"{title} added successfully!"

    # Register a member
    def register_member(self, name, member_id, member_type):

        if not name:
            return "Please enter member name."

        if self.find_member(member_id):
            return "Member ID already exists."

        if member_type == "Normal":
            member = NormalMember(name, member_id)

        elif member_type == "Pro":
            member = ProMember(name, member_id)

        else:
            return "Invalid member type."

        self.members.append(member)
        Members.total_members += 1

        return f"{name} registered successfully!"

    # Find a book
    def find_book(self, title):

        for book in self.books:

            if book.title.lower() == title.lower():
                return book

        return None

    # Find a member
    def find_member(self, member_id):

        for member in self.members:

            if member.member_id == member_id:
                return member

        return None

    # Borrow a book
    def borrow_book(self, member_id, title):

        member = self.find_member(member_id)
        book = self.find_book(title)

        if member is None:
            return "Member not found."

        if book is None:
            return "Book not found."

        if len(member.borrowed_books) >= member.borrow_limit:
            return "Borrowing limit reached."

        if member.borrow_book(book):
            return f"{title} borrowed successfully by {member.name}."

        return "Book is not available."

    # Return a book
    def return_book(self, member_id, title):

        member = self.find_member(member_id)
        book = self.find_book(title)

        if member is None:
            return "Member not found."

        if book is None:
            return "Book not found."

        if member.return_book(book):
            return f"{title} returned successfully."

        return "This member did not borrow this book."

    # Show all books
    def show_all_books(self):

        if not self.books:
            return "No books in the library."

        result = []

        for book in self.books:
            result.append(book.book_info())

        return "\n\n--------------------\n\n".join(result)

    # Show available books
    def show_available_books(self):

        available = [
            book for book in self.books
            if book.available_copies > 0
        ]

        if not available:
            return "No available books."

        return "\n".join(
            f"{book.title} - {book.available_copies} available"
            for book in available
        )

    # Show members
    def show_members(self):

        if not self.members:
            return "No registered members."

        return "\n".join(
            str(member) for member in self.members
        )

    # Show member borrowed books
    def show_member_books(self, member_id):

        member = self.find_member(member_id)

        if member is None:
            return "Member not found."

        return member.display_borrowed_books()

    # Statistics
    def show_statistics(self):

        return (
            f"Total Books: {Books.total_books}\n"
            f"Total Copies: {Books.total_copies}\n"
            f"Total Members: {Members.total_members}"
        )
