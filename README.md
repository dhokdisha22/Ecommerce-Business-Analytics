
# 🛒 E-commerce Business Analytics

## 📌 Project Overview

E-commerce Business Analytics is a data analysis project that explores sales performance, customer behaviour, product categories, payment methods, customer reviews, and delivery performance.

The project uses Python, SQL, SQLite, and Streamlit to transform raw e-commerce data into meaningful business insights through an interactive dashboard.

## 🎯 Project Objectives

- Analyse overall sales and revenue.
- Identify top-performing product categories.
- Understand customer distribution.
- Analyse payment preferences.
- Evaluate delivery performance.
- Explore customer satisfaction and reviews.
- Build an interactive business analytics dashboard.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SQL
- SQLite
- Streamlit
- Plotly
- VS Code

## 📊 Key Features

- Business performance KPIs.
- Monthly revenue analysis.
- Top 10 product categories.
- Payment method analysis.
- Customer review analysis.
- Delivery performance analysis.
- Customer location analysis.
- Order status analysis.
- Interactive date filters.
- Interactive charts.
- CSV report download.

## 📂 Project Structure

```text
Ecommerce-Business-Analytics/
│
├── data/
│   └── raw/
│
├── images/
│
├── notebooks/
│
├── powerbi/
│   └── app.py
│
├── reports/
│
├── sql/
│   ├── queries/
│   │   ├── 01_order_analysis.sql
│   │   ├── 02_revenue_analysis.sql
│   │   ├── 03_customer_analysis.sql
│   │   ├── 04_product_analysis.sql
│   │   ├── 05_payment_analysis.sql
│   │   └── 06_delivery_analysis.sql
│   │
│   ├── create_database.py
│   ├── import_data.py
│   └── run_sql_files.py
│
├── src/
│   └── load_data.py
│
├── .gitignore
└── README.md
```

## 📈 Dashboard Metrics

| Metric | Result |
|---|---:|
| Total Orders | 99,441 |
| Total Customers | 99,441 |
| Order Items | 112,650 |
| Product Sales | R$13,591,643.70 |
| Average Order Value | R$137.75 |
| Delivery Rate | 97.02% |
| Average Customer Rating | 4.09/5 |

## 🚀 How to Run the Project

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd Ecommerce-Business-Analytics
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install pandas numpy matplotlib seaborn streamlit plotly
```

### 6. Download the dataset

Download the Olist Brazilian E-Commerce Public Dataset from Kaggle and place the required CSV files inside:

```text
data/raw/
```

### 7. Create and import the database

```bash
python sql/create_database.py
python sql/import_data.py
```

### 8. Run SQL analysis

```bash
python sql/run_sql_files.py
```

### 9. Launch the dashboard

```bash
python -m streamlit run powerbi/app.py
```

## 📁 Dataset Source

Olist Brazilian E-Commerce Public Dataset

Source: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

The dataset contains historical Brazilian e-commerce transactions from 2016–2018.

Please refer to the dataset's license and attribution requirements. Raw dataset files are not included in this repository.

## 👩‍💻 Project Purpose

This project was developed to strengthen practical skills in data analytics, SQL, Python, data visualization, and business intelligence.

It demonstrates how raw business data can be transformed into meaningful insights that support data-driven decision-making.
