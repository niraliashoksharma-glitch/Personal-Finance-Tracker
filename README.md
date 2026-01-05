# Week 4 – Personal Finance Tracker 💰

## 📌 Project Description
The **Personal Finance Tracker** is a Python-based console application that helps users manage their daily expenses, categorize spending, and generate useful financial reports.  
This project demonstrates **file handling, modular programming, data persistence, and error handling** concepts learned in Weeks 1–4.

---

## 📚 Concepts Covered
- File Handling (Read / Write)
- JSON and CSV files
- Error & Exception Handling
- Context Managers (`with` statement)
- Modular Code Structure
- Input Validation
- Debugging Techniques
- Data Persistence

---

## 🛠️ Features
- Add new expenses with validation
- Categorize expenses (Food, Transport, Bills, Entertainment, etc.)
- Save expenses to a JSON file
- Load saved data on program start
- Generate monthly reports
- View category-wise spending summary
- Search and filter expenses
- Export expenses to CSV
- Backup and restore expense data
- User-friendly menu-driven interface

---

## 📂 Project Structure
week4-finance-tracker/
│
├── finance_tracker/
│ ├── init.py
│ ├── main.py
│ ├── expense.py
│ ├── expense_manager.py
│ ├── file_handler.py
│ ├── reports.py
│ └── utils.py
│
├── data/
│ ├── expenses.json
│ ├── backup/
│ └── exports/
│
├── tests/
│ ├── test_expense.py
│ ├── test_file_handler.py
│ └── test_reports.py
│
├── run.py
├── README.md
├── .gitignore
└── requirements.txt

yaml
Copy code

---

## ⚙️ Technical Requirements
- File-based data storage (JSON / CSV)
- Modular Python architecture
- Comprehensive error handling
- Input validation for all fields
- Report generation and summaries
- Backup and recovery mechanism

---

## ▶️ How to Run the Project
1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/week4-finance-tracker.git
Navigate to the project folder:

bash
Copy code
cd week4-finance-tracker
Run the application:

bash
Copy code
python run.py
🧠 Sample Menu Output
markdown
Copy code
========================================
        PERSONAL FINANCE TRACKER
========================================
1. Add New Expense
2. View All Expenses
3. Search Expenses
4. Generate Monthly Report
5. Category Breakdown
6. Set/Update Budget
7. Export Data to CSV
8. Backup/Restore Data
0. Exit
📊 Example Use Case
User adds daily expenses

Data is saved automatically

Monthly summary is generated

CSV export allows Excel analysis

Backup ensures data safety

🧪 Testing
Unit tests are provided to verify:

Expense validation

File read/write operations

Report calculations

Run tests using:

bash
Copy code
pytest