# 🏦 Customer Retention Analytics

### Banking Customer Behaviour Analysis & Retention Intelligence Dashboard

**Project developed under: Unified Mentor**

---

## 🚀 Live Demo

Explore the deployed Customer Retention Analytics Dashboard:

🔗 **[Open Live Dashboard](https://customer-retention-analytics-report.streamlit.app/)**

The application includes:
- Engagement Overview
- Product Utilization Analysis
- Customer Risk Analysis
- Retention Strength Analysis

## 📌 Project Overview

Customer retention is one of the major challenges in the banking industry. Understanding customer behaviour, engagement, product utilization, and churn patterns helps financial institutions make better business decisions and develop effective retention strategies.

**Customer Retention Analytics** is an interactive banking analytics dashboard developed using Python and Streamlit. It analyzes customer data to identify engagement patterns, understand product usage, examine customer risk, and evaluate retention strength.

The project transforms raw banking customer data into meaningful insights through data preprocessing, exploratory data analysis, feature engineering, analytical modules, and interactive visualizations.

## 🎯 Project Objectives

- Analyze customer engagement and activity patterns.
- Understand customer churn behaviour.
- Examine banking product utilization.
- Identify customer segments that may require additional attention.
- Evaluate customer retention patterns.
- Develop data-driven business recommendations.
- Present analytical findings through an interactive dashboard.

## 📊 Dashboard Modules

The application consists of five main dashboard sections.

### 1. Main Dashboard

Provides an overall summary of the banking customer dataset and important analytical information.

**Key features:**
- Dataset overview and dimensions.
- Customer engagement summary.
- Important dataset information.
- Overall analytical insights.

### 2. Engagement Overview

Analyzes customer activity and engagement patterns to understand their relationship with customer retention.

**Key features:**
- Active and inactive customer analysis.
- Customer engagement distribution.
- Engagement and churn comparison.
- Customer engagement insights.
- Recommended business actions.

### 3. Product Utilization

Examines how customers utilize banking products and explores product usage patterns.

**Key features:**
- Product usage distribution.
- Customer segmentation by product count.
- Product utilization analysis.
- Relationship between product usage and churn.

### 4. Customer Risk Analysis

Examines customer characteristics and identifies customer segments that may require additional retention attention.

**Key features:**
- Customer risk analysis.
- Age-based customer segmentation.
- Geographic analysis.
- Product and engagement patterns.
- High-risk segment identification.
- Business recommendations.

### 5. Retention Strength

Evaluates customer retention patterns using descriptive indicators based on customer activity and banking product usage.

**Key features:**
- Retention strength distribution.
- Customer segmentation.
- Activity and product usage analysis.
- Retention-related insights.

---

## 📂 Dataset Information

**Dataset:** European Bank Customer Dataset

**Dataset location:**
- Raw data: `data/raw/European_Bank.csv`
- Processed data: `data/processed/European_Bank_cleaned.csv`

The dataset contains 10,000 customer records.

### Important Dataset Attributes

| Attribute | Description |
|---|---|
| CustomerId | Unique customer identifier |
| CreditScore | Customer credit score |
| Geography | Customer location |
| Gender | Customer gender |
| Age | Customer age |
| Tenure | Number of years associated with the bank |
| Balance | Customer account balance |
| NumOfProducts | Number of banking products |
| HasCrCard | Credit card ownership indicator |
| IsActiveMember | Customer activity indicator |
| EstimatedSalary | Estimated customer salary |
| Exited | Customer churn indicator |

**Target Variable: `Exited`**

- `0` – Customer retained.
- `1` – Customer exited.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Streamlit | Interactive dashboard development |
| Matplotlib / Seaborn | Data visualization |
| HTML | Dashboard structure and custom tables |
| CSS | Dashboard styling |
| Jupyter Notebook | Exploratory data analysis |
| Pytest | Testing analytical modules |

---

## 🏗️ Project Architecture

The project follows a modular structure that separates dashboard development, data processing, analytical operations, feature engineering, metrics, visualizations, and testing.

```text
customer-retention-analytics/
│
├── .streamlit/
│   └── config.toml
│
├── app/
│   ├── streamlit_app.py
│   ├── __init__.py
│   │
│   ├── components/
│   │   ├── sidebar.py
│   │   └── __init__.py
│   │
│   └── pages/
│       ├── 01_Engagement_Overview.py
│       ├── 02_Product_Utilization.py
│       ├── 03_Customer_Risk_Analysis.py
│       └── 04_Retention_Strength.py
│
├── data/
│   ├── raw/
│   │   └── European_Bank.csv
│   │
│   └── processed/
│       └── European_Bank_cleaned.csv
│
├── notebooks/
│   ├── 01_dataset_inspection.ipynb
│   ├── 02_data_cleaning.ipynb
│   ├── 03_exploratory_data_analysis.ipynb
│   ├── 04_engagement_analysis.ipynb
│   ├── 05_product_utilization_analysis.ipynb
│   └── 06_retention_analysis.ipynb
│
├── reports/
│   ├── executive_summary.md
│   └── research_paper.md
│
├── src/
│   ├── __init__.py
│   │
│   ├── analysis/
│   │   ├── engagement_analysis.py
│   │   ├── product_analysis.py
│   │   ├── retention_analysis.py
│   │   └── __init__.py
│   │
│   ├── data/
│   │   ├── preprocessing.py
│   │   └── __init__.py
│   │
│   ├── features/
│   │   ├── feature_engineering.py
│   │   └── __init__.py
│   │
│   ├── metrics/
│   │   ├── retention_metrics.py
│   │   └── __init__.py
│   │
│   └── visualization/
│       ├── charts.py
│       └── __init__.py
│
├── tests/
│   ├── test_engagement_analysis.py
│   ├── test_feature_engineering.py
│   ├── test_metrics.py
│   ├── test_preprocessing.py
│   ├── test_product_analysis.py
│   ├── test_retention_analysis.py
│   └── __init__.py
│
├── requirements.txt
├── .gitignore
└── README.md
```


## ⚙️ Installation and Setup

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone <your-github-repository-url>
```

### 2. Navigate to the Project Directory

```bash
cd customer-retention-analytics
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

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 5. Install Required Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Streamlit Dashboard

```bash
python -m streamlit run app/streamlit_app.py
```

The application will start locally and provide a URL in the terminal. Open that URL in your browser to access the dashboard.

---

## 🧪 Testing

The project includes a dedicated test suite for important analytical and data-processing modules.

Run the tests using:

```bash
python -m pytest -q
```

This executes the available tests and displays a summary of the results.

---

## 📈 Business Value

This project demonstrates how banking customer data can be converted into actionable analytical insights.

It helps explore:

- Customer engagement and activity patterns.
- Differences in churn behaviour between customer groups.
- Banking product utilization patterns.
- Customer segments requiring additional retention attention.
- Opportunities for improving customer relationships.

The findings can support banking teams in developing more informed customer engagement and retention strategies.

---

## ⚠️ Analytical Limitations

- The analysis is based on historical customer records.
- Historical patterns do not guarantee future customer behaviour.
- Observed relationships do not establish causation.
- Rule-based retention indicators are descriptive and should not be interpreted as validated predictive models.
- Business recommendations are proposed strategies, not guaranteed outcomes.
- The effectiveness of retention campaigns requires real-world implementation and outcome evaluation.

---

## 👨‍💻 Project Information

| Category | Details |
|---|---|
| Project Name | Customer Retention Analytics |
| Domain | Banking Analytics |
| Subdomains | Customer Analytics, Business Intelligence |
| Development Framework | Streamlit |
| Programming Language | Python |
| Project Organization | Unified Mentor |
| Project Type | Data Analytics & Interactive Dashboard |

---

## 🚀 Conclusion

Customer Retention Analytics demonstrates the practical application of Python, data preprocessing, exploratory data analysis, feature engineering, analytical modules, and interactive visualization in the banking domain.

By organizing customer information into meaningful analytical views, the project provides a foundation for understanding customer behaviour and supporting data-driven retention decisions.

**Understand Customers. Discover Patterns. Strengthen Retention.**
