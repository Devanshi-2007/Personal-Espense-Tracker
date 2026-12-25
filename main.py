
from operations import (
    add_expense,
    view_expenses,
    search_expense,
    update_expense,
    delete_expense,
    total_expenses,
    monthly_summary
)

while True:
    print("\n===== PERSONAL EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Search Expense by Category")
    print("4. Update Expense")
    print("5. Delete Expense")
    print("6. Calculate Total Expenses")
    print("7. Monthly Expense Summary")
    print("8. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        add_expense()

    elif choice == '2':
        view_expenses()

    elif choice == '3':
        search_expense()

    elif choice == '4':
        update_expense()

    elif choice == '5':
        delete_expense()

    elif choice == '6':
        total_expenses()

    elif choice == '7':
        monthly_summary()

    elif choice == '8':
        print("Thank you for using Personal Expense Tracker!")
        break

    else:
        print("Invalid choice! Please try again.")
