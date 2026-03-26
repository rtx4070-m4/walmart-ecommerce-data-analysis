# Data-Driven Insights for E-Commerce Enhancement

### Walmart Product Dataset Analysis

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-green)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Scikit--Learn-orange)
![EDA](https://img.shields.io/badge/EDA-Data%20Exploration-purple)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

---

# Project Overview

This project explores Walmart’s e-commerce product dataset to extract meaningful insights that can improve online retail operations. By leveraging data science techniques such as **data cleaning, exploratory data analysis, feature engineering, and predictive modeling**, the project aims to uncover patterns in product pricing, brand distribution, and product availability.

The goal is to transform raw product catalog data into **actionable insights** that can support better decision-making in pricing strategies, inventory management, and product recommendations.

---

# Key Objectives

* Analyze Walmart product dataset to understand pricing patterns
* Identify relationships between product attributes such as brand, category, and price
* Detect anomalies and outliers in product pricing
* Perform feature engineering to enhance analytical insights
* Build predictive models for real-world e-commerce use cases
* Present findings using clear data visualizations

---

# Dataset Description

The dataset contains detailed information about products listed on Walmart’s online platform.

### Important Attributes

| Attribute       | Description                              |
| --------------- | ---------------------------------------- |
| Unique ID       | Unique identifier for each product       |
| Crawl Timestamp | Time when the product data was collected |
| Product URL     | Link to the product listing              |
| Product Name    | Name/title of the product                |
| Description     | Detailed product description             |
| List Price      | Original product price                   |
| Sale Price      | Discounted product price                 |
| Brand           | Manufacturer or brand name               |
| Item Number     | Internal Walmart inventory identifier    |
| GTIN            | Global Trade Item Number                 |
| Package Size    | Package dimension or size                |
| Category        | Product category                         |
| Postal Code     | Region associated with product           |
| Available       | Product availability status              |

---

# Project Workflow

The project follows a structured data science pipeline.

## 1. Data Acquisition

* Import Walmart product dataset
* Validate dataset structure and attributes

## 2. Data Cleaning

* Handle missing values
* Remove duplicates
* Correct inconsistent data types

## 3. Exploratory Data Analysis (EDA)

* Distribution of product prices
* Brand frequency analysis
* Category-based insights
* Price vs discount trends

## 4. Feature Engineering

* Discount calculation
* Price segmentation
* Category-level aggregations

## 5. Outlier Detection

* Interquartile Range (IQR)
* Z-score analysis
* Visualization techniques

## 6. Predictive Modeling

Potential models include:

* Price prediction models
* Demand forecasting models
* Recommendation systems

---

# Project Structure

```
walmart-ecommerce-data-analysis
│
├── data
│   └── walmart_ecommerce_dataset.csv
│
├── notebooks
│   └── walmart_analysis.ipynb
│
├── code
│   └── analysis_pipeline.py
│
├── reports
│   └── walmart_project_report.txt
│
├── presentations
│   └── presentation_outline.txt
│
├── media
│
└── github
    └── README.md
```

---

# Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Scikit-Learn
* Jupyter Notebook

---

# Example Analysis

Some of the insights explored in this project include:

* Distribution of product prices across categories
* Brand dominance in Walmart’s catalog
* Discount patterns between list price and sale price
* Availability patterns of products

---

# How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/rtx4070-m4/walmart-ecommerce-data-analysis.git
```

### 2. Navigate to project directory

```bash
cd walmart-ecommerce-data-analysis
```

### 3. Install dependencies

```bash
pip install pandas matplotlib seaborn scikit-learn
```

### 4. Run the analysis pipeline

```bash
python code/analysis_pipeline.py
```

---

# Results & Insights

The analysis reveals several key patterns:

* Significant price variation across product categories
* Strong brand presence influencing product availability
* Discount patterns affecting sale price distribution
* Opportunities for optimized pricing strategies

These insights can help improve **inventory planning, marketing strategies, and pricing decisions**.

---

# Future Improvements

Possible enhancements to this project include:

* Building a recommendation system
* Implementing demand forecasting models
* Deploying an interactive dashboard using Streamlit
* Automating data collection using web scraping
* Integrating real-time analytics pipelines

---

# Author

**Tanuj Chaudhary**

GitHub:
https://github.com/rtx4070-m4

---

# License

This project is licensed under the **MIT License**.

---

# Acknowledgements

Dataset source: Walmart Product Dataset
Used for educational and analytical purposes.
