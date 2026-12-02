import mysql.connector

# 1. Establish Database Connection
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Dovlin@007",
        database="library_db",
        use_pure=True
    )

# 2. Add a New Book
def add_book():
    title = input("Enter book title: ")
    author = input("Enter author name: ")
    copies = int(input("Enter total number of copies: "))

    conn = get_connection()
    cursor = conn.cursor()
    query = "INSERT INTO books (title, author, total_copies, available_copies) VALUES (%s, %s, %s, %s)"
    cursor.execute(query, (title, author, copies, copies))
    conn.commit()
    print(f"\n[Success] '{title}' added to the library!")
    cursor.close()
    conn.close()

# 3. View All Books
def view_books():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM books")
    records = cursor.fetchall()

    print("\n--- Library Inventory ---")
    print(f"{'ID':<5} {'Title':<70} {'Author':<25} {'Available/Total'}")
    print("-" * 75)
    for row in records:
        print(f"{row[0]:<5} {row[1]:<70} {row[2]:<25} {row[4]}/{row[3]}")
    
    cursor.close()
    conn.close()

# 4. Search book
def search_book():
    keyword = input("\nEnter book title or author to search: ").strip()
    conn = get_connection()
    cursor = conn.cursor()
    
    sql = "SELECT * FROM books WHERE title LIKE %s OR author LIKE %s"
    pattern = f"%{keyword}%"
    cursor.execute(sql, (pattern, pattern))
    records = cursor.fetchall()

    if not records:
        print(f"No books found matching '{keyword}'.")
    else:
        print("\n--- Search Results ---")
        print(f"{'ID':<5} {'Title':<75} {'Author':<25} {'Available/Total'}")
        print("-" * 115)
        for row in records:
            title = (row[1][:50])
            author = (row[2][:25])
            print(f"{row[0]:<5} {title:<75} {author:<25} {row[4]}/{row[3]}")

    cursor.close()
    conn.close()

# 5. Issue a Book
def issue_book():
    book_id = int(input("Enter Book ID to issue: "))
    student_name = input("Enter Student Name: ")
    student_id = input("Enter Student ID: ")

    conn = get_connection()
    cursor = conn.cursor()

    # Check if book exists and has available copies
    cursor.execute("SELECT available_copies FROM books WHERE book_id = %s", (book_id,))
    result = cursor.fetchone()

    if result and result[0] > 0:
        # Insert into issued_books and decrement available copies
        cursor.execute(
            "INSERT INTO issued_books (book_id, student_name, student_id) VALUES (%s, %s, %s)",
            (book_id, student_name, student_id)
        )
        cursor.execute(
            "UPDATE books SET available_copies = available_copies - 1 WHERE book_id = %s",
            (book_id,)
        )
        conn.commit()
        print("\n[Success] Book issued successfully!")
    else:
        print("\n[Error] Book is unavailable or invalid Book ID.")

    cursor.close()
    conn.close()

# 6. Return a Book
def return_book():
    issue_id = int(input("Enter Issue ID to return: "))

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT book_id FROM issued_books WHERE issue_id = %s", (issue_id,))
    result = cursor.fetchone()

    if result:
        book_id = result[0]
        # Delete issue record and increment available copies
        cursor.execute("DELETE FROM issued_books WHERE issue_id = %s", (issue_id,))
        cursor.execute(
            "UPDATE books SET available_copies = available_copies + 1 WHERE book_id = %s",
            (book_id,)
        )
        conn.commit()
        print("\n[Success] Book returned successfully!")
    else:
        print("\n[Error] Invalid Issue ID.")

    cursor.close()
    conn.close()

# 7. View Issued Books
def view_issued_books():
    conn = get_connection()
    cursor = conn.cursor()
    query = """
        SELECT i.issue_id, b.title, i.student_name, i.student_id, i.issue_date 
        FROM issued_books i
        JOIN books b ON i.book_id = b.book_id
    """
    cursor.execute(query)
    records = cursor.fetchall()

    if not records:
        print("\n----------No books are currently issued----------")
    else:
        print("\n--- Issued Books ---")
        print(f"{'Issue ID':<10} {'Book Title':<25} {'Student':<20} {'Student ID':<15} {'Issue Date'}")
        print("-" * 85)
        for row in records:
            print(f"{row[0]:<10} {row[1]:<25} {row[2]:<20} {row[3]:<15} {row[4]}")

        cursor.close()
        conn.close()

# Main Menu Loop
def main():
    while True:
        print("\n1. Add Book")
        print("2. View Books")
        print("3. Search Book")
        print("4. Issue Book")
        print("5. Return Book")
        print("6. View Issued Book")
        print("7. Exit")
        
        choice = input("Enter your choice: ").strip()

        if choice == '1':
            add_book()
        elif choice == '2':      # Must be quotes around '2' and match the menu number
            view_books()
        elif choice == '3':
            search_book()
        elif choice == '4':
            issue_book()
        elif choice == '5':
            return_book()
        elif choice == '6':
            view_issued_books()
        elif choice == '7':
            print("Exiting...")
            break
        else:
            print("Invalid choice! Please try again.")

if __name__ == "__main__":
    main()
