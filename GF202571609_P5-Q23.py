import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Keep input and output files next to this Python script.
ORDERS_FILE = "orders.csv"
CUSTOMERS_FILE = "customers.csv"
CLEAN_FILE = "clean_orders.csv"
PLOT_FILE = "output.png"


def main():
    print("=" * 60)
    print("E-COMMERCE ORDERS: CLEANING AND MERGING")
    print("=" * 60)

    # Read both source CSV files with pandas.
    orders = pd.read_csv(ORDERS_FILE)
    customers = pd.read_csv(CUSTOMERS_FILE)
    print(f"\n1. INPUT DATA\nOriginal orders: {len(orders)} rows")

    # Drop only rows that are exact duplicates across all columns.
    orders = orders.drop_duplicates().copy()
    print(f"After removing exact duplicates: {len(orders)} rows")

    # Remove the currency label, convert the values to numbers, and let invalid
    # or blank values become NaN so pandas can identify them as missing.
    orders["amount"] = pd.to_numeric(
        orders["amount"].astype("string").str.replace("Rs.", "", regex=False).str.strip(),
        errors="coerce",
    )

    # Calculate the median from non-missing amounts on Delivered orders only.
    delivered_amounts = orders.loc[
        orders["status"].eq("Delivered"), "amount"
    ].dropna()
    if delivered_amounts.empty:
        raise ValueError("Cannot fill missing amounts: no Delivered amounts are available.")
    delivered_median = float(delivered_amounts.median())
    orders["amount"] = orders["amount"].fillna(delivered_median)

    # A blank city is a known customer with an unknown city. The unmatched C06
    # order is handled separately after merging.
    customers["city"] = customers["city"].fillna("Unknown")

    print(f"Delivered-order median used for missing amount: {delivered_median:.1f}")

    print("\n2. MERGING CUSTOMERS")
    left_merged = orders.merge(
        customers, on="customer_id", how="left", validate="many_to_one", indicator=True
    )
    inner_merged = orders.merge(customers, on="customer_id", how="inner", validate="many_to_one")
    print(f"Left merge rows: {len(left_merged)}")
    print(f"Inner merge rows: {len(inner_merged)}")
    print("The left merge keeps every cleaned order. The inner merge keeps only orders whose customer_id exists in customers.csv.")
    unmatched_ids = sorted(set(orders["customer_id"]) - set(customers["customer_id"]))
    if unmatched_ids:
        print("Orders without a matching customer record: " + ", ".join(unmatched_ids))
        left_merged["name"] = left_merged["name"].fillna("Unknown")
        left_merged["city"] = left_merged["city"].fillna("Unknown")
    else:
        print("All orders have a matching customer record.")

    print("\n3. ANALYSIS")
    delivered_revenue = (
        # Count customers with a matching customer row. The known C03 customer
        # has an Unknown city; unmatched C06 is safely kept in the export but
        # is not attributed to a customer city.
        left_merged.loc[
            left_merged["status"].eq("Delivered") & left_merged["_merge"].eq("both")
        ]
        .groupby("city", dropna=False)["amount"]
        .sum()
        .sort_index()
    )
    print("Delivered revenue by city:")
    for city, revenue in delivered_revenue.items():
        print(f"  {city}: {revenue:g}")

    cancelled_count = int(orders["status"].eq("Cancelled").sum())
    cancellation_rate = cancelled_count / len(orders) * 100 if len(orders) else 0.0
    print(f"Cancelled orders: {cancelled_count} of {len(orders)}")
    print(f"Cancellation rate: {cancellation_rate:.2f}%")

    print("\n4. VISUALIZATION")
    sns.set_theme(style="whitegrid")
    plt.figure(figsize=(8, 5))
    sns.countplot(data=orders, x="status", order=orders["status"].value_counts().index)
    plt.title("E-commerce Orders by Status")
    plt.xlabel("Order Status")
    plt.ylabel("Number of Orders")
    plt.tight_layout()
    plt.savefig(PLOT_FILE, dpi=150)
    print(f"Order status chart saved as {PLOT_FILE}")
    plt.show()

    print("\n5. EXPORT")
    left_merged = left_merged.drop(columns="_merge")
    left_merged.to_csv(CLEAN_FILE, index=False)
    print(f"Cleaned left-merged data saved as {CLEAN_FILE} (without DataFrame index).")


if __name__ == "__main__":
    main()
