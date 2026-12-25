
from database import get_connection

def add_expense():
    print("\n--- Add New Expense ---")

    title = input("Enter expense title: ")
    amount = float(input("Enter amount: "))
    category = input("Enter category: ")
    expense_date = input("Enter date (YYYY-MM-DD): ")
    description = input("Enter description: ")

    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO expenses
    (title, amount, category, expense_date, description)
    VALUES (%s, %s, %s, %s, %s)
    """

    values = (title, amount, category, expense_date, description)

    cursor.execute(query, values)
    conn.commit()

    print("\nExpense added successfully!")

    cursor.close()
    conn.close()

def view_expenses():
    print("\n--- All Expenses ---")

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM expenses")

    records = cursor.fetchall()

    if not records:
        print("No expenses found.")
    else:
        for expense in records:
            print("--------------------------------")
            print("ID:", expense[0])
            print("Title:", expense[1])
            print("Amount: ₹", expense[2])
            print("Category:", expense[3])
            print("Date:", expense[4])
            print("Description:", expense[5])

    cursor.close()
    conn.close()


def search_expense():
    print("\n--- Search Expenses ---")

    category = input("Enter category to search: ")

    conn = get_connection()
    cursor = conn.cursor()

    query = "SELECT * FROM expenses WHERE category = %s"
    cursor.execute(query, (category,))

    records = cursor.fetchall()

    if not records:
        print("No expenses found in this category.")
    else:
        for expense in records:
            print("--------------------------------")
            print("ID:", expense[0])
            print("Title:", expense[1])
            print("Amount: ₹", expense[2])
            print("Category:", expense[3])
            print("Date:", expense[4])
            print("Description:", expense[5])

    cursor.close()
    conn.close()


def update_expense():
    print("\n--- Update Expense ---")

    expense_id = int(input("Enter expense ID to update: "))

    title = input("Enter new title: ")
    amount = float(input("Enter new amount: "))
    category = input("Enter new category: ")
    expense_date = input("Enter new date (YYYY-MM-DD): ")
    description = input("Enter new description: ")

    conn = get_connection()
    cursor = conn.cursor()

    query = """
    UPDATE expenses
    SET title = %s, amount = %s, category = %s,
        expense_date = %s, description = %s
    WHERE id = %s
    """

    values = (title, amount, category, expense_date,
              description, expense_id)

    cursor.execute(query, values)
    conn.commit()

    if cursor.rowcount > 0:
        print("Expense updated successfully!")
    else:
        print("Expense ID not found.")

    cursor.close()
    conn.close()


def delete_expense():
    print("\n--- Delete Expense ---")

    expense_id = int(input("Enter expense ID to delete: "))

    conn = get_connection()
    cursor = conn.cursor()

    query = "DELETE FROM expenses WHERE id = %s"
    cursor.execute(query, (expense_id,))
    conn.commit()

    if cursor.rowcount > 0:
        print("Expense deleted successfully!")
    else:
        print("Expense ID not found.")

    cursor.close()
    conn.close()


def total_expenses():
    print("\n--- Total Expenses ---")

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT SUM(amount) FROM expenses")

    result = cursor.fetchone()

    total = result[0] if result[0] is not None else 0

    print("Your Total Expenses: ₹", total)

    cursor.close()
    conn.close()


def monthly_summary():
    print("\n--- Monthly Expense Summary ---")

    year = input("Enter year (YYYY): ")
    month = input("Enter month (MM): ")

    conn = get_connection()
    cursor = conn.cursor()

    query = """
    SELECT category, SUM(amount)
    FROM expenses
    WHERE YEAR(expense_date) = %s
    AND MONTH(expense_date) = %s
    GROUP BY category
    """

    cursor.execute(query, (year, month))
    records = cursor.fetchall()

    if not records:
        print("No expenses found for this month.")
    else:
        total = 0

        for category, amount in records:
            print(category, ": ₹", amount)
            total += amount

        print("-------------------------")
        print("Monthly Total: ₹", total)

    cursor.close()
    conn.close()
