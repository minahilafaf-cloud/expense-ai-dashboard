# import sqlite3

# # database file ka path
# conn = sqlite3.connect("database/expenses.db")  # agar file exist na kare, to new create ho jayegi
# cursor = conn.cursor()

# # table create karo
# cursor.execute("""
# CREATE TABLE IF NOT EXISTS expenses (
#     id INTEGER PRIMARY KEY AUTOINCREMENT,
#     date TEXT,
#     category TEXT,
#     amount REAL,
#     note TEXT
# )
# """)

# # sample data insert karo
# cursor.execute("INSERT INTO expenses (date, category, amount, note) VALUES ('2026-04-01', 'Food', 500, 'Lunch')")
# cursor.execute("INSERT INTO expenses (date, category, amount, note) VALUES ('2026-04-01', 'Transport', 200, 'Bus')")
# cursor.execute("INSERT INTO expenses (date, category, amount, note) VALUES ('2026-04-02', 'Shopping', 1500, 'Clothes')")

# conn.commit()
# conn.close()
# print("Database created with sample data!")











# import sqlite3
# import os

# os.makedirs("database", exist_ok=True)

# conn = sqlite3.connect("database/expenses.db")
# cursor = conn.cursor()

# cursor.execute("""
# CREATE TABLE IF NOT EXISTS expenses (
#     id INTEGER PRIMARY KEY AUTOINCREMENT,
#     title TEXT,
#     category TEXT,
#     amount REAL,
#     expense_date TEXT
# )
# """)

# cursor.execute("DELETE FROM expenses")

# sample_expenses = [
#     ("Monthly Rent", "Rent", 25000, "2026-04-01"),
#     ("Electricity Bill", "Bills", 4800, "2026-04-02"),
#     ("Internet Package", "Bills", 2500, "2026-04-03"),
#     ("Petrol", "Transport", 6000, "2026-04-04"),
#     ("Uber", "Transport", 1800, "2026-04-05"),
#     ("Groceries", "Food", 9500, "2026-04-06"),
#     ("Pizza Order", "Food", 2200, "2026-04-07"),
#     ("Coffee", "Food", 700, "2026-04-08"),
#     ("Netflix", "Entertainment", 1100, "2026-04-09"),
#     ("Cinema", "Entertainment", 2500, "2026-04-10"),
#     ("Shopping", "Lifestyle", 8000, "2026-04-11")
# ]

# cursor.executemany(
#     "INSERT INTO expenses (title, category, amount, expense_date) VALUES (?, ?, ?, ?)",
#     sample_expenses
# )

# conn.commit()
# conn.close()

# print("Database aur sample expense data create ho gaya")










# import sqlite3
# import os

# # folder ensure karo
# os.makedirs("database", exist_ok=True)

# conn = sqlite3.connect("database/expenses.db")
# cursor = conn.cursor()

# # =========================
# # EXPENSES TABLE (existing)
# # =========================
# cursor.execute("""
# CREATE TABLE IF NOT EXISTS expenses (
#     id INTEGER PRIMARY KEY AUTOINCREMENT,
#     title TEXT,
#     category TEXT,
#     amount REAL,
#     expense_date TEXT
# )
# """)

# # =========================
# # USERS TABLE (NEW 🔥)
# # =========================
# cursor.execute("""
# CREATE TABLE IF NOT EXISTS users (
#     id INTEGER PRIMARY KEY AUTOINCREMENT,
#     email TEXT UNIQUE,
#     password TEXT
# )
# """)

# # =========================
# # SAMPLE DATA (optional)
# # =========================

# cursor.execute("DELETE FROM expenses")

# sample_expenses = [
#     ("Monthly Rent", "Rent", 25000, "2026-04-01"),
#     ("Electricity Bill", "Bills", 4800, "2026-04-02"),
#     ("Internet Package", "Bills", 2500, "2026-04-03"),
#     ("Petrol", "Transport", 6000, "2026-04-04"),
#     ("Uber", "Transport", 1800, "2026-04-05"),
#     ("Groceries", "Food", 9500, "2026-04-06"),
#     ("Pizza Order", "Food", 2200, "2026-04-07"),
#     ("Coffee", "Food", 700, "2026-04-08"),
#     ("Netflix", "Entertainment", 1100, "2026-04-09"),
#     ("Cinema", "Entertainment", 2500, "2026-04-10"),
#     ("Shopping", "Lifestyle", 8000, "2026-04-11")
# ]

# cursor.executemany(
#     "INSERT INTO expenses (title, category, amount, expense_date) VALUES (?, ?, ?, ?)",
#     sample_expenses
# )

# conn.commit()
# conn.close()

# print("Database + Users table + Sample data ready ✅")









import sqlite3
import os

os.makedirs("database", exist_ok=True)

conn = sqlite3.connect("database/expenses.db")
cursor = conn.cursor()

# 🔥 DROP OLD TABLE (IMPORTANT)
cursor.execute("DROP TABLE IF EXISTS expenses")

# ✅ NEW TABLE WITH USER
cursor.execute("""
CREATE TABLE expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    category TEXT,
    amount REAL,
    expense_date TEXT,
    user_email TEXT
)
""")

# (optional sample data)
sample_expenses = [
    ("Pizza", "Food", 1200, "2026-04-01", "test@gmail.com"),
    ("Uber", "Travel", 800, "2026-04-02", "test@gmail.com"),
]

cursor.executemany(
    "INSERT INTO expenses (title, category, amount, expense_date, user_email) VALUES (?, ?, ?, ?, ?)",
    sample_expenses
)

conn.commit()
conn.close()

print("✅ Database recreated with user_email")