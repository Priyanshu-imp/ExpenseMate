
import sqlite3

def create_connection():

    conn = sqlite3.connect("expense.db")

    return conn


def create_tables():

    conn = create_connection()

    cursor = conn.cursor()

    # Expenses table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            payment_method TEXT NOT NULL,
            expense_date TEXT NOT NULL
        )
    """)

    # Friends table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS friends (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()

    conn.close()


if __name__ == "__main__":
    create_tables()
    print("Database and tables created successfully!")


def add_expense(title, amount, category, payment_method, expense_date):

    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO expenses
        (title, amount, category, payment_method, expense_date)
        VALUES (?, ?, ?, ?, ?)
    """, (title, amount, category, payment_method, expense_date))

    conn.commit()
    conn.close()


def get_expenses():

    conn = create_connection()

    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM expenses
        ORDER BY expense_date DESC, id DESC
    """)

    expenses = cursor.fetchall()

    conn.close()

    return expenses


def update_expense(expense_id, title, amount, category,
                   payment_method, expense_date):

    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE expenses
        SET title = ?,
            amount = ?,
            category = ?,
            payment_method = ?,
            expense_date = ?
        WHERE id = ?
    """, (
        title,
        amount,
        category,
        payment_method,
        expense_date,
        expense_id
    ))

    conn.commit()
    conn.close()


def delete_expense(expense_id):

    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM expenses WHERE id = ?",
        (expense_id,)
    )

    conn.commit()
    conn.close()

