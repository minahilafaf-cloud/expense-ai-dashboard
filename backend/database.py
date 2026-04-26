# import sqlite3

# DB_PATH = "database/expenses.db"


# def get_expenses():
#     conn = sqlite3.connect(DB_PATH)
#     conn.row_factory = sqlite3.Row
#     cursor = conn.cursor()

#     cursor.execute("SELECT * FROM expenses ORDER BY expense_date DESC")
#     data = cursor.fetchall()

#     conn.close()
#     return [dict(row) for row in data]


# def add_expense(title, category, amount, expense_date):
#     conn = sqlite3.connect(DB_PATH)
#     cursor = conn.cursor()

#     cursor.execute(
#         "INSERT INTO expenses (title, category, amount, expense_date) VALUES (?, ?, ?, ?)",
#         (title, category, amount, expense_date)
#     )

#     conn.commit()
#     conn.close()


# def total_expense():
#     conn = sqlite3.connect(DB_PATH)
#     cursor = conn.cursor()

#     cursor.execute("SELECT SUM(amount) FROM expenses")
#     total = cursor.fetchone()[0]

#     conn.close()
#     return total or 0





# helpfull code

# import sqlite3

# DB_PATH = "database/expenses.db"


# # 🔹 GET EXPENSES (user-based 🔥)
# def get_expenses(user_email):
#     conn = sqlite3.connect(DB_PATH)
#     conn.row_factory = sqlite3.Row
#     cursor = conn.cursor()

#     cursor.execute(
#         "SELECT * FROM expenses WHERE user_email=? ORDER BY expense_date DESC",
#         (user_email,)
#     )

#     data = cursor.fetchall()
#     conn.close()

#     return [dict(row) for row in data]


# # 🔹 ADD EXPENSE (UPDATED 🔥)
# def add_expense(title, category, amount, expense_date, user_email):
#     conn = sqlite3.connect(DB_PATH)
#     cursor = conn.cursor()

#     cursor.execute(
#         "INSERT INTO expenses (title, category, amount, expense_date, user_email) VALUES (?, ?, ?, ?, ?)",
#         (title, category, amount, expense_date, user_email)
#     )

#     conn.commit()
#     conn.close()


# # 🔹 TOTAL EXPENSE (user-based 🔥)
# def total_expense(user_email):
#     conn = sqlite3.connect(DB_PATH)
#     cursor = conn.cursor()

#     cursor.execute(
#         "SELECT SUM(amount) FROM expenses WHERE user_email=?",
#         (user_email,)
#     )

#     total = cursor.fetchone()[0]
#     conn.close()

#     return total or 0

# # ............................................







import sqlite3

DB_PATH = "database/expenses.db"


def get_expenses(user_email):
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM expenses WHERE user_email=? ORDER BY expense_date DESC",
        (user_email,)
    )

    data = cursor.fetchall()
    conn.close()

    return [dict(row) for row in data]


def add_expense(title, category, amount, expense_date, user_email):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO expenses (title, category, amount, expense_date, user_email) VALUES (?, ?, ?, ?, ?)",
        (title, category, amount, expense_date, user_email)
    )

    conn.commit()
    conn.close()


def total_expense(user_email):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT SUM(amount) FROM expenses WHERE user_email=?",
        (user_email,)
    )

    total = cursor.fetchone()[0]
    conn.close()

    return total or 0


# 🔥 DELETE ALL (NEW MONTH RESET)
def delete_all_expenses(user_email):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM expenses WHERE user_email=?",
        (user_email,)
    )

    conn.commit()
    conn.close()


# 🔥 DELETE SINGLE EXPENSE
def delete_expense_by_id(expense_id, user_email):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM expenses WHERE id=? AND user_email=?",
        (expense_id, user_email)
    )

    conn.commit()
    conn.close()