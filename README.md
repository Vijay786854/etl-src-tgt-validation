# ETL Data Validation Automation Framework

## 📌 Overview

This project automates ETL data validation between source and target systems using Python and PyTest.

## 🛠 Tech Stack

* Python
* PyTest
* Oracle DB
* Pandas

## ✅ Features

* Row count validation
* Null check validation
* Duplicate check validation
* Source vs Target data comparison
* Mismatch report generation (CSV)

## 📂 Project Structure

* config/ → DB and table configs
* db/ → Database connection
* utils/ → Helper functions
* tests/ → PyTest test cases
* reports/ → Output mismatch reports

## ▶️ How to Run

```bash
pip install -r requirements.txt
pytest -v
```

## 📊 Output

* Generates mismatch reports in `reports/` folder

## 💼 Use Case

Helps automate ETL testing and data validation in data pipelines.
