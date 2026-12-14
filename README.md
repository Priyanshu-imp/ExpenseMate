# 💰 ExpenseMate – Personal Expense Tracker

ExpenseMate is a Python-based personal expense management application built using Streamlit and SQLite. It allows users to track daily expenses, manage transactions, search and filter records, and visualize spending patterns through interactive charts.

## 🚀 Features

- **Add Expenses:** Record expenses with title, amount, category, date, and payment method.
- **View Expenses:** View all recorded transactions in a structured table.
- **Edit Expenses:** Update existing expense details.
- **Delete Expenses:** Remove unwanted expense records with confirmation.
- **Search Expenses:** Search transactions by expense name.
- **Filter Expenses:** Filter records by category, payment method, and date range.
- **Expense Analytics:** Calculate total spending, transaction count, and average expense.
- **Category-wise Analysis:** Visualize spending distribution across different categories.
- **Monthly Spending Trends:** Track monthly expenses through interactive bar charts.
- **Persistent Storage:** Store expense records locally using SQLite.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| SQLite | Database management |
| Pandas | Data manipulation and analysis |
| Plotly | Interactive data visualization |

## 📁 Project Structure

```text
ExpenseMate/
│
├── app.py
├── database.py
├── requirements.txt
├── expense.db
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone <your-repository-url>
```

### 2. Navigate to the Project Directory

```bash
cd ExpenseMate
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
.venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
streamlit run app.py
```

The application will open automatically in your default browser.

If it doesn't, open:

```text
http://localhost:8501
```

## 🗄️ Database

ExpenseMate uses SQLite for local data storage.

The database contains:
- **Expenses:** Stores transaction details such as title, amount, category, payment method, and date.
- **Friends:** Stores friend details for potential future bill-splitting functionality.

The database and required tables are initialized automatically when the application starts.

## 📊 Analytics

ExpenseMate provides:
- Total spending overview.
- Total number of transactions.
- Average expense calculation.
- Category-wise spending distribution.
- Monthly expense trends.

## 🔮 Future Improvements

- Bill splitting among friends.
- Group expense management.
- Payment settlement tracking.
- Budget planning and alerts.
- AI-powered expense categorization and spending insights.

## 👨‍💻 Author

Developed as a personal Python project to explore application development, database management, data analysis, and visualization.

---

**ExpenseMate – Track Your Money. Understand Your Spending.**