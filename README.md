# Sales Data ETL Automation Pipeline

## Project Overview

This project implements a Python-based ETL (Extract → Transform → Load) pipeline for processing a sales dataset.

The pipeline automatically:

* Loads raw sales data
* Cleans structural issues
* Creates business analytics metrics
* Validates data quality
* Exports a structured dataset ready for analysis

The goal is to demonstrate a **scalable backend data automation workflow**.

---

## Dataset

Source dataset: Superstore Sales Dataset

Size:

* Rows: 51,290
* Columns: 27 (reduced to 26 after cleaning)

---

## Pipeline Architecture

```
Extract
   ↓
Clean
   ↓
Transform
   ↓
Validate
   ↓
Load
```

---

## Features

### Data Cleaning

* Remove non-informative column `记录数`
* Convert `Order.Date` and `Ship.Date` to datetime format

### Business Transformations

* Profit Margin calculation
* Shipping duration calculation
* Profit per unit metric
* Net revenue calculation

### Data Validation

* Prevent negative sales values
* Ensure valid quantities
* Detect impossible shipping dates

### Logging

Pipeline execution is recorded in a log file for debugging.

---

## Project Structure

```
sql_etl_project/
│
├── datasets
│    sales_raw.csv
│
├── scripts
│    explore_data.py
│    etl_pipeline.py
│
├── outputs
│    sales_final.csv
│
├── logs
│    etl_pipeline.log
│
└── README.md
```

---

## How to Run the Pipeline

Navigate to the scripts folder and run:

```
python etl_pipeline.py
```

The pipeline will generate:

```
outputs/sales_final.csv
```

---

## Technologies Used

* Python
* Pandas
* Logging module
* SQLite-ready architecture

---

## Key Learning Outcomes

* ETL pipeline architecture
* Data cleaning automation
* Business metric engineering
* Data validation design
* Modular Python development
* Git version control workflow
