# 🧹 DataSweeper

A lightning-fast, highly reliable automated CSV and Excel data cleaner designed for data engineers, analysts, and data scientists.

## ✨ Features
- **Column Standardization:** Converts messy column headers (e.g., "First Name!") into standard snake_case formats (`first_name`).
- **Null Value Handling:** Automatically drops completely empty rows/columns, and smartly imputes remaining missing values.
- **Deduplication:** Removes duplicate rows instantly.
- **Beautiful Output:** Powered by `rich` to give you a gorgeous terminal summary of exactly what changed.

## 📦 Installation

```bash
git clone https://github.com/P1Piyush/data-sweeper.git
cd data-sweeper
pip install -r requirements.txt
pip install -e .
```

## 🚀 Usage

Run the tool against any messy CSV or Excel file:
```bash
data-sweeper dirty_data.csv
```
This will automatically generate a new file called `dirty_data_cleaned.csv` in the same directory!

## 🤝 Contributing
Feel free to open a Pull Request to add more advanced cleaning heuristics (like date standardizations or categorical encodings).

## 📄 License
MIT License
