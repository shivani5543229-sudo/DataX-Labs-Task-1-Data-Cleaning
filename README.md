# DataX Labs - Task 1: Data Cleaning

## Project Overview

This project focuses on cleaning and preparing a marketing campaign dataset using Python and Pandas.

The objective is to identify and handle missing values, suspicious data points, duplicate records, and incorrect data types so that the dataset is ready for further analysis.

## Dataset

The dataset contains customer information, purchasing behavior, campaign responses, and marketing interaction data.

- Rows: 2,240
- Columns: 29
- Source file: `marketing_campaign.csv`

## Tools & Technologies

- Python
- Pandas
- VS Code
- Git & GitHub

## Data Cleaning Steps

The following cleaning steps were performed:

1. Loaded the raw marketing campaign dataset using Pandas.
2. Checked the dataset structure, columns, data types, and missing values.
3. Checked for duplicate records.
4. Identified 24 missing values in the `Income` column.
5. Identified one suspicious `Income` value of `666666`.
6. Replaced the suspicious value with a missing value.
7. Filled missing `Income` values using the median income.
8. Converted `Dt_Customer` from text to datetime format.
9. Saved the cleaned dataset as a new CSV file.

## Missing Value Handling

The `Income` column contained 24 missing values.

Since income data can be skewed and the dataset contained an extreme value, the median was used for imputation instead of the mean.

The median income used for imputation was:

`51,381.5`

After cleaning, the dataset contains:

`0 missing values`

## Outlier Handling

The `Income` column contained one suspicious value:

`666666`

This value was treated as a missing value and replaced using the median income.

This decision was documented rather than deleting the entire record.

## Date Conversion

The `Dt_Customer` column was originally stored as text.

It was converted into a proper datetime data type using Pandas so that the column can be used correctly for future date-based analysis.

## Duplicate Records

No duplicate records were found in the dataset.

- Duplicate rows: `0`

## Final Result

After cleaning:

- Rows: `2,240`
- Columns: `29`
- Missing values: `0`
- Duplicate rows: `0`
- Cleaned dataset successfully created.

## Project Structure

```text
DataX_Task_1/
│
├── .vscode/
│   └── data_cleaning.py
│
├── data/
│   ├── raw/
│   │   └── marketing_campaign.csv
│   │
│   └── cleaned/
│       └── marketing_campaign_cleaned.csv
│
└── README.md