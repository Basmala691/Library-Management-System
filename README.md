📚 Library Management System
A Library Management System built using Python, Object-Oriented Programming (OOP), and Gradio. The application provides a simple graphical interface to manage books, members, borrowing, and returning operations.

✨ Features
• Book Management: Add new books and manage the number of available copies.
• Member Registration: Register new members with unique IDs.
• Membership Types: Support for Normal and Pro members.
• Borrow Books: Allow members to borrow books according to their membership limits.
• Return Books: Return borrowed books and update available copies.
• Book Search: Find books by title.
• View Books: Display all books and currently available books.
• Member Management: View registered members and their borrowed books.
• Library Statistics: Display total books, copies, and members.

🛠️ Technologies Used
• Python
• Gradio
• Object-Oriented Programming (OOP)

🧠 OOP Concepts Applied
• Encapsulation: Organizing data and related methods inside classes.
• Inheritance: Creating NormalMember and ProMember from the Members base class.
• Polymorphism: Using different borrowing behaviors for different member types.
• Method Overriding: Overriding the borrow_book() method in child classes.
• Class Attributes: Tracking the total number of books, copies, and members.

📁 Project Structure
Library_System/
│
├── models/
│   ├── init.py
│   ├── book.py
│   └── member.py
│
├── services/
│   ├── init.py
│   └── library_manager.py
│
├── interface/
│   ├── init.py
│   └── app.py
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
⚙️ Installation
1. Clone the repository:
git clone https://github.com/USERNAME/Library-Management-System.git
2. Navigate to the project folder:
cd Library-Management-System
3. Install the required