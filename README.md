# 💰 Expense Tracker MCP Server

A Model Context Protocol (MCP) server that helps you track and manage personal expenses directly from Claude Desktop. Add expenses, categorize spending, view summaries, and analyze your financial habits with AI assistance.

## ✨ Features

- **Add Expenses**: Record expenses with amount, category, and description
- **Category Tracking**: Organize expenses by custom categories (Food, Transport, Entertainment, etc.)
- **Total Calculations**: Get instant totals for all expenses or by category
- **Expense Listing**: View all recorded expenses with details
- **Delete Expenses**: Remove incorrect or duplicate entries
- **Category Summary**: See spending breakdown by category with totals
- **Persistent Storage**: All expenses saved to `expenses.json` automatically
- **AI Analysis**: Let Claude analyze your spending patterns and provide insights

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Claude Desktop app with MCP support
- `fastmcp` package

### Installation

```bash
# Clone the repository
git clone <repository-url>
cd expense-tracker

# Install dependencies
pip install fastmcp
```

### Configure MCP Server

Add to your Claude Desktop config file:

**MacOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
**Windows**: `%APPDATA%/Claude/claude_desktop_config.json`

```json
{
  "mcpServers": {
    "expense-tracker": {
      "command": "python",
      "args": ["/path/to/your/expense_tracker_mcp.py"]
    }
  }
}
```

Restart Claude Desktop after updating the config.

## 📖 How to Use

### Adding Expenses

```
Add an expense of $45.50 for groceries at Whole Foods
Add $12 for lunch, category: Food
Record $60 expense for Uber rides in Transport category
```

### View Total Expenses

```
What's my total spending?
Show me all my expenses
How much have I spent so far?
```

### Category Analysis

```
Show me all my Food expenses
How much did I spend on Transport?
Get expenses in Entertainment category
```

### Summary & Insights

```
Give me a category summary
What's my spending breakdown by category?
Analyze my spending patterns
Which category do I spend most on?
```

### Delete Expenses

```
Delete expense with ID 5
Remove the last expense I added
```

## 🛠️ Available Tools

### `add_expense`
**Parameters:**
- `amount` (float): Expense amount
- `category` (str): Expense category
- `description` (str, optional): Additional details

**Example:**
```python
add_expense(amount=25.99, category="Food", description="Lunch at cafe")
```

### `get_total_expenses`
Returns total amount spent across all expenses

### `get_expenses_by_category`
**Parameters:**
- `category` (str): Category name to filter by

Returns all expenses in a specific category with total

### `list_all_expenses`
Returns detailed list of all recorded expenses

### `delete_expense`
**Parameters:**
- `expense_id` (int): ID of expense to delete

Removes an expense from records

### `get_category_summary`
Returns spending breakdown grouped by category, sorted by total amount

## 📁 Project Structure

```
expense-tracker/
├── expense_tracker_mcp.py    # MCP server code
├── expenses.json             # Auto-generated expense data
└── README.md                 # This file
```

## 💡 Usage Tips

**Smart Categories**: Use consistent category names for better tracking:
- Food, Groceries, Dining
- Transport, Commute, Gas
- Entertainment, Movies, Games
- Shopping, Clothing, Electronics
- Bills, Utilities, Rent
- Health, Medical, Fitness

**Descriptive Notes**: Add details to expenses for better recall:
```
Add $45 for groceries - weekly shopping at Target
Add $8.50 for coffee - morning meeting at Starbucks
```

**Regular Reviews**: Ask Claude to analyze your spending:
```
Analyze my spending from the past week
What categories should I reduce spending on?
Compare my Food vs Entertainment expenses
```

**AI Insights**: Let Claude help with budgeting:
```
I want to save $500/month. Analyze my expenses and suggest where to cut back
Create a monthly budget based on my spending patterns
What's my average daily spending?
```

## 📊 Example Workflow

```
You: "Add $52.30 for groceries at Trader Joe's, category Food"
Claude: ✅ Expense added successfully! ID: 1, Amount: $52.30, Category: Food

You: "Add $15 for Uber to work, Transport"
Claude: ✅ Expense added successfully! ID: 2, Amount: $15.00, Category: Transport

You: "Add $45 for dinner with friends, Food"
Claude: ✅ Expense added successfully! ID: 3, Amount: $45.00, Category: Food

You: "Give me a category summary"
Claude: 
Expense Summary by Category:

Food: $97.30 (2 transactions)
Transport: $15.00 (1 transaction)

Grand Total: $112.30

You: "What percentage of my spending is on food?"
Claude: Based on your expenses, Food accounts for 86% of your total spending 
($97.30 out of $112.30). This is quite high - would you like suggestions 
for reducing food expenses?
```

## 🔧 Data Storage

- Expenses are stored in `expenses.json` in the same directory as the script
- Data persists across Claude Desktop sessions
- JSON format makes it easy to backup or migrate data
- Each expense has a unique ID, timestamp, and categorization

**Example expenses.json:**
```json
[
  {
    "id": 1,
    "amount": 52.30,
    "category": "Food",
    "description": "Groceries at Trader Joe's",
    "date": "2025-11-02 14:30:22"
  },
  {
    "id": 2,
    "amount": 15.00,
    "category": "Transport",
    "description": "Uber to work",
    "date": "2025-11-02 15:45:10"
  }
]
```

## 🚧 Future Enhancements

- [ ] Date range filtering (weekly, monthly, yearly views)
- [ ] Budget limits and alerts per category
- [ ] Export to CSV or Excel
- [ ] Recurring expense templates
- [ ] Multi-currency support
- [ ] Visual charts and graphs
- [ ] Expense splitting for shared costs
- [ ] Receipt image attachment
- [ ] Monthly/yearly comparison reports
- [ ] Custom category creation and management

## 🔒 Privacy & Security

- All data stored locally on your machine
- No cloud sync or external services
- `expenses.json` contains your financial data - keep it secure
- Consider backing up the file regularly

## 💰 Advanced Use Cases

**Budget Tracking:**
```
I have a $500/month food budget. How am I doing this month?
Alert me if my Transport spending exceeds $100
```

**Spending Analysis:**
```
What's my average weekly spending?
Compare my spending this month vs last month
Show me my top 5 most expensive purchases
```

**Financial Planning:**
```
Based on my spending, how much can I save monthly?
What's the best category to cut back on?
Project my annual expenses based on current patterns
```

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

## 📝 License

MIT License

---

**Made with ❤️ using FastMCP and Claude AI**
**Track smarter, spend wiser! 💸**
