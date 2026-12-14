
import gradio as gr


def create_app(library):

    with gr.Blocks(title="Library Management System") as app:

        gr.Markdown("# Library Management System")
        gr.Markdown("Manage books, members and borrowing operations.")

        # =========================
        # Add Book Tab
        # =========================

        with gr.Tab("Add Book"):

            gr.Markdown("### Add a New Book")

            title = gr.Textbox(label="Book Title")
            author = gr.Textbox(label="Author")
            year = gr.Number(label="Publication Year", precision=0)
            copies = gr.Number(label="Number of Copies", value=1, precision=0)

            add_button = gr.Button("Add Book")
            add_output = gr.Textbox(label="Result")

            add_button.click(
                fn=lambda t, a, y, c: library.add_book(
                    t, a, int(y), int(c)
                ),
                inputs=[title, author, year, copies],
                outputs=add_output
            )

        # =========================
        # Register Member Tab
        # =========================

        with gr.Tab("Register Member"):

            gr.Markdown("### Register a New Member")

            member_name = gr.Textbox(label="Member Name")
            member_id = gr.Number(label="Member ID", precision=0)

            member_type = gr.Dropdown(
                choices=["Normal", "Pro"],
                label="Member Type",
                value="Normal"
            )

            register_button = gr.Button("Register Member")
            register_output = gr.Textbox(label="Result")

            register_button.click(
                fn=lambda n, i, t: library.register_member(
                    n, int(i), t
                ),
                inputs=[member_name, member_id, member_type],
                outputs=register_output
            )

        # =========================
        # Borrow Book Tab
        # =========================

        with gr.Tab("Borrow Book"):

            gr.Markdown("### Borrow a Book")

            borrow_id = gr.Number(label="Member ID", precision=0)
            borrow_title = gr.Textbox(label="Book Title")

            borrow_button = gr.Button("Borrow Book")
            borrow_output = gr.Textbox(label="Result")

            borrow_button.click(
                fn=lambda i, t: library.borrow_book(
                    int(i), t
                ),
                inputs=[borrow_id, borrow_title],
                outputs=borrow_output
            )

        # =========================
        # Return Book Tab
        # =========================

        with gr.Tab("Return Book"):

            gr.Markdown("### Return a Book")

            return_id = gr.Number(label="Member ID", precision=0)
            return_title = gr.Textbox(label="Book Title")

            return_button = gr.Button("Return Book")
            return_output = gr.Textbox(label="Result")

            return_button.click(
                fn=lambda i, t: library.return_book(
                    int(i), t
                ),
                inputs=[return_id, return_title],
                outputs=return_output
            )

        # =========================
        # View Books Tab
        # =========================

        with gr.Tab("View Books"):

            all_books_button = gr.Button("Show All Books")
            available_button = gr.Button("Show Available Books")

            books_output = gr.Textbox(
                label="Books Information",
                lines=12
            )

            all_books_button.click(
                fn=library.show_all_books,
                inputs=None,
                outputs=books_output
            )

            available_button.click(
                fn=library.show_available_books,
                inputs=None,
                outputs=books_output
            )

        # =========================
        # View Members Tab
        # =========================

        with gr.Tab("View Members"):

            members_button = gr.Button("Show Members")
            members_output = gr.Textbox(
                label="Members",
                lines=8
            )

            members_button.click(
                fn=library.show_members,
                inputs=None,
                outputs=members_output
            )

            gr.Markdown("### View Member Borrowed Books")

            search_member_id = gr.Number(
                label="Member ID",
                precision=0
            )

            search_button = gr.Button("Show Borrowed Books")
            borrowed_output = gr.Textbox(
                label="Borrowed Books",
                lines=5
            )

            search_button.click(
                fn=lambda i: library.show_member_books(int(i)),
                inputs=search_member_id,
                outputs=borrowed_output
            )

        # =========================
        # Statistics Tab
        # =========================

        with gr.Tab("Statistics"):

            stats_button = gr.Button("Show Statistics")
            stats_output = gr.Textbox(label="Library Statistics")

            stats_button.click(
                fn=library.show_statistics,
                inputs=None,
                outputs=stats_output
            )

    return app
