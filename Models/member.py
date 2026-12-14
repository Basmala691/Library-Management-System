
class Members:

    total_members = 0

    def __init__(self, name, member_id):

        self.name = name
        self.member_id = member_id
        self.borrowed_books = []

    def borrow_book(self, book):

        if book.borrow():

            self.borrowed_books.append(book)
            return True

        return False

    def return_book(self, book):

        if book in self.borrowed_books:

            if book.return_book():

                self.borrowed_books.remove(book)
                return True

        return False

    def display_borrowed_books(self):

        if not self.borrowed_books:
            return "No borrowed books."

        return "\n".join(str(book) for book in self.borrowed_books)

    def __str__(self):

        return f"Name: {self.name}, ID: {self.member_id}"


class NormalMember(Members):

    def __init__(self, name, member_id):

        super().__init__(name, member_id)
        self.borrow_limit = 2

    def borrow_book(self, book):

        if len(self.borrowed_books) >= self.borrow_limit:
            return False

        return super().borrow_book(book)


class ProMember(Members):

    def __init__(self, name, member_id):

        super().__init__(name, member_id)
        self.borrow_limit = 10

    def borrow_book(self, book):

        if len(self.borrowed_books) >= self.borrow_limit:
            return False

        return super().borrow_book(book)
