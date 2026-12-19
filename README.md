## Week 3 – SQLite Database and Error Handling

### Overview
In Week 3, PyAnalytics was upgraded from CSV-based storage to an SQLite database using Python's built-in sqlite3 module.

### New Features
- SQLite database integration.
- Created expenses table.
- Added INSERT and SELECT SQL operations.
- Parameterized SQL queries to prevent SQL injection.
- Category-wise expense summaries using GROUP BY.
- CSV data import into SQLite.
- Duplicate expense prevention during CSV import.
- Monthly expense filtering.
- Error handling using try-except.
- Command-line arguments using argparse.

### Commands

**Display help**
```bash
python main.py --help
```

**Import CSV**
```bash
python main.py import expenses.csv
```

**Display expense summary**
```bash
python main.py summary
```

**Monthly summary**
```bash
python main.py summary --month 2025-03
```

**Add an expense**
```bash
python main.py add --date 2025-03-20 --category Food --description Lunch --amount 150
```

### Technologies Used
- Python
- SQLite3
- Argparse
- CSV

### Learning Outcomes
Learned database integration, SQL queries, duplicate prevention, command-line interfaces and error handling in Python.