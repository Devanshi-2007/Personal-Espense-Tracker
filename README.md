# Personal Expense Tracker

A Python and MySQL-based application to manage and track daily personal expenses.

## Features
- Add new expenses
- View all expenses
- Search expenses by category
- Update existing expenses
- Delete expenses
- Calculate total expenses
- Generate monthly expense summaries by category

## Technologies Used
- Python
- MySQL
- MySQL Connector
- Python-dotenv

## Database Structure

**Table:** expenses

| Column | Description |
|---|---|
| id | Unique expense ID |
| title | Expense name |
| amount | Expense amount |
| category | Expense category |
| expense_date | Date of expense |
| description | Additional details |

## Setup Instructions

1. Clone or download this repository.
2. Install the required packages:

   `pip install -r requirements.txt`

3. Create a MySQL database named `expense_tracker`.
4. Create the `expenses` table using the SQL structure provided in the project.
5. Copy `.env.example` to `.env`.
6. Add your own MySQL credentials to `.env`.
7. Run the application:

   `python main.py`

## Learning Outcomes
- Python and MySQL integration
- SQL CRUD operations
- Database management
- Environment variable configuration
- Expense tracking and SQL aggregation