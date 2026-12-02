# E-commerce Orders: Cleaning and Merging

A small Python data-cleaning project for the Python Application Programming practical examination (Question Set P5-Q23). It demonstrates CSV loading, data cleaning, pandas merges, grouped analysis, plotting, and CSV export using a supplied e-commerce dataset.

## Project files

| File | Purpose |
| --- | --- |
| `GF202571609_P5-Q23.py` | Loads the input data, performs the analysis, creates the chart, and writes the cleaned export. |
| `orders.csv` | Order records containing an exact duplicate and one missing amount. |
| `customers.csv` | Customer details containing a missing city; customer C06 is intentionally absent. |
| `clean_orders.csv` | Generated cleaned left-merged dataset, with no DataFrame index column. |
| `output.png` | Generated countplot showing the number of orders by status. |
| `requirements.txt` | Python package dependencies. |
| `.gitignore` | Ignores Python cache, virtual environment, and editor-generated files. |

## Requirements

- Python 3
- pandas
- seaborn
- matplotlib

Install dependencies from the project directory:

```bash
python -m pip install -r requirements.txt
```

## Run

From the project directory, run:

```bash
python GF202571609_P5-Q23.py
```

The script prints section headings and analysis results, saves `clean_orders.csv` and `output.png` in the current working directory, and displays the chart when a graphical display is available. In a headless environment, set a non-interactive Matplotlib backend (for example, `MPLBACKEND=Agg`) to save the chart without opening a window.

## What the program does

1. Reads both CSV files with pandas and removes exact duplicate order rows.
2. Removes the `Rs.` prefix, converts amounts to numbers, calculates the median from non-missing Delivered amounts, and fills the missing amount with that median.
3. Replaces the blank city for known customer C03 with `Unknown`.
4. Performs left and inner merges on `customer_id`, prints row counts, and safely labels missing customer details for unmatched order C06. The left merge keeps every order; the inner merge keeps only orders with a matching customer.
5. Calculates Delivered revenue grouped by city for matched customers and the cancellation rate: cancelled orders divided by all cleaned orders, multiplied by 100.
6. Saves and displays a Seaborn countplot of order status.
7. Writes the cleaned left-merged data to `clean_orders.csv` without the DataFrame index.

## Results from the supplied data

- Original order rows: **10**
- Rows after exact duplicate removal: **9**
- Delivered-order median used to fill the missing amount: **1250.0**
- Left merge: **9 rows**
- Inner merge: **8 rows**
- Cancellation rate: **22.22%** (2 cancelled orders out of 9 cleaned orders)

Delivered revenue by customer city:

| City | Revenue |
| --- | ---: |
| Shimla | 2249 |
| Solan | 899 |
| Unknown (known customer C03) | 1250 |
| Chandigarh | 3200 |

Order 1008 belongs to customer C06, who has no row in `customers.csv`. It is retained in the left merge with unknown customer details and omitted from the inner merge. It is not attributed to a city in the revenue summary because there is no matching customer record.

## Practical follow-up answers

**B1.** Nine rows remain after duplicate removal. The fill value is a Delivered-order median of 1250.0. Delivered revenue is Shimla 2249, Solan 899, Unknown 1250, and Chandigarh 3200.

**B2.** The left merge keeps all nine cleaned orders, while the inner merge keeps only the eight with matching customer records. Order 1008 (customer C06) causes the difference because C06 is absent from the customer file. The cancellation rate is 22.22%.

## Student details

- **Name:** Arpit Singh
- **Registration ID:** GF202571609
- **University:** Shoolini University
- **Course:** Python Application Programming
- **Question Set:** P5-Q23
