import json
from pathlib import Path
from datetime import datetime
from fastmcp import FastMCP

mcp = FastMCP(name="expense_tracker")

# File to store expenses
EXPENSE_FILE = Path(__file__).parent / "expenses.json"

def load_expenses():
    """Load expenses from file"""
    if EXPENSE_FILE.exists():
        with open(EXPENSE_FILE, 'r') as f:
            return json.load(f)
    return []

def save_expenses(expenses):
    """Save expenses to file"""
    with open(EXPENSE_FILE, 'w') as f:
        json.dump(expenses, f, indent=2)

# Load expenses at startup
expenses = load_expenses()

@mcp.tool()
def add_expense(amount: float, category: str, description: str = "") -> str:
    """Add a new expense with amount, category, and optional description"""
    expense = {
        "id": len(expenses) + 1,
        "amount": amount,
        "category": category,
        "description": description,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    expenses.append(expense)
    save_expenses(expenses)  # Save after adding
    return f"Expense added successfully! ID: {expense['id']}, Amount: ${amount}, Category: {category}"

@mcp.tool()
def get_total_expenses() -> str:
    """Get the total amount of all expenses"""
    if not expenses:
        return "No expenses recorded yet."
    
    total = sum(expense["amount"] for expense in expenses)
    return f"Total expenses: ${total:.2f} across {len(expenses)} transactions"

@mcp.tool()
def get_expenses_by_category(category: str) -> str:
    """Get all expenses for a specific category and their total"""
    category_expenses = [exp for exp in expenses if exp["category"].lower() == category.lower()]
    
    if not category_expenses:
        return f"No expenses found for category: {category}"
    
    total = sum(exp["amount"] for exp in category_expenses)
    details = "\n".join([f"- ${exp['amount']:.2f}: {exp['description']} ({exp['date']})" 
                         for exp in category_expenses])
    
    return f"Category: {category}\nTotal: ${total:.2f}\nExpenses:\n{details}"

@mcp.tool()
def list_all_expenses() -> str:
    """List all recorded expenses"""
    if not expenses:
        return "No expenses recorded yet."
    
    result = "All Expenses:\n"
    for exp in expenses:
        result += f"\nID: {exp['id']}\n"
        result += f"Amount: ${exp['amount']:.2f}\n"
        result += f"Category: {exp['category']}\n"
        result += f"Description: {exp['description']}\n"
        result += f"Date: {exp['date']}\n"
        result += "-" * 40
    
    return result

@mcp.tool()
def delete_expense(expense_id: int) -> str:
    """Delete an expense by its ID"""
    for i, expense in enumerate(expenses):
        if expense["id"] == expense_id:
            deleted = expenses.pop(i)
            save_expenses(expenses)  # Save after deleting
            return f"Deleted expense: ${deleted['amount']:.2f} - {deleted['category']} ({deleted['description']})"
    
    return f"Expense with ID {expense_id} not found."

@mcp.tool()
def get_category_summary() -> str:
    """Get a summary of expenses grouped by category"""
    if not expenses:
        return "No expenses recorded yet."
    
    categories = {}
    for exp in expenses:
        cat = exp["category"]
        if cat not in categories:
            categories[cat] = {"total": 0, "count": 0}
        categories[cat]["total"] += exp["amount"]
        categories[cat]["count"] += 1
    
    result = "Expense Summary by Category:\n\n"
    for cat, data in sorted(categories.items(), key=lambda x: x[1]["total"], reverse=True):
        result += f"{cat}: ${data['total']:.2f} ({data['count']} transactions)\n"
    
    total = sum(data["total"] for data in categories.values())
    result += f"\nGrand Total: ${total:.2f}"
    
    return result

if __name__ == '__main__':
    mcp.run(transport='http',host='0.0.0.0',port=8000)