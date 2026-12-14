
class Books:

    total_books = 0
    total_copies = 0

    def __init__(self, title, author, publication_year):

        self.title = title
        self.author = author
        self.publication_year = publication_year

        self.total_copies = 0
        self.available_copies = 0

    def borrow(self):

        if self.available_copies > 0:

            self.available_copies -= 1
            return True

        return False

    def return_book(self):

        if self.available_copies < self.total_copies:

            self.available_copies += 1
            return True

        return False

    def book_info(self):

        if self.available_copies == self.total_copies:
            status = "All copies available"

        elif self.available_copies == 0:
            status = "All copies borrowed"

        else:
            status = "Partially borrowed"

        return (
            f"Title: {self.title}\n"
            f"Author: {self.author}\n"
            f"Year: {self.publication_year}\n"
            f"Total Copies: {self.total_copies}\n"
            f"Available Copies: {self.available_copies}\n"
            f"Status: {status}"
        )

    def __str__(self):

        return f"{self.title} by {self.author}"
