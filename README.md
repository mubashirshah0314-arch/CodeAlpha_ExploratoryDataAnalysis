# CodeAlpha Exploratory Data Analysis

## Project Overview

This project performs Exploratory Data Analysis (EDA) on a dataset containing information about 1,000 books.

The analysis explores the dataset structure, data quality, descriptive statistics, rating patterns, price distribution, potential outliers, and the relationship between book prices and ratings.

## Objective

The objectives of this project are to:

- Understand the dataset structure.
- Check data types.
- Identify missing values.
- Check for duplicate records.
- Generate descriptive statistics.
- Analyze rating distribution.
- Analyze book price categories.
- Investigate the relationship between price and rating.
- Detect possible price outliers.
- Answer meaningful questions based on the data.

## Dataset

The dataset contains information about 1,000 books scraped from the Books to Scrape website.

### Columns

| Column | Description |
|---|---|
| Title | Name of the book |
| Price | Price of the book |
| Rating | Book rating from 1 to 5 |

## Technologies Used

- Python
- Pandas
- Matplotlib

## Project Structure

```text
CodeAlpha_EDA/
│
├── data/
│   └── books.csv
│
├── outputs/
│
├── eda.py
├── README.md
├── requirements.txt
└── .gitignore