import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

DB_PATH = "online_retail.db"

def q(conn, sql):
    return pd.read_sql_query(sql, conn)

def main():
    conn = sqlite3.connect(DB_PATH)

    # KPI 1: Total Revenue
    total_revenue = q(conn, """
        SELECT ROUND(SUM(Revenue), 2) AS total_revenue
        FROM transactions;
    """)

    # KPI 2: Average Order Value (AOV)
    aov = q(conn, """
        WITH order_totals AS (
          SELECT InvoiceNo, SUM(Revenue) AS order_revenue
          FROM transactions
          GROUP BY InvoiceNo
        )
        SELECT ROUND(AVG(order_revenue), 2) AS avg_order_value
        FROM order_totals;
    """)

    # KPI 3: Monthly Revenue Trend
    monthly_revenue = q(conn, """
        SELECT
          substr(InvoiceDate, 1, 7) AS month,
          ROUND(SUM(Revenue), 2) AS revenue
        FROM transactions
        GROUP BY month
        ORDER BY month;
    """)

    # KPI 4: Top 10 Countries by Revenue
    top_countries = q(conn, """
        SELECT
          Country,
          ROUND(SUM(Revenue), 2) AS revenue
        FROM transactions
        GROUP BY Country
        ORDER BY revenue DESC
        LIMIT 10;
    """)

    # KPI 5: Top 10 Products by Revenue
    top_products = q(conn, """
        SELECT
          StockCode,
          Description,
          ROUND(SUM(Revenue), 2) AS revenue
        FROM transactions
        GROUP BY StockCode, Description
        ORDER BY revenue DESC
        LIMIT 10;
    """)

    conn.close()

    print("\n=== KPI SUMMARY (Online Retail: SQL + Python) ===")

    print("\n1) Total Revenue")
    print(total_revenue)

    print("\n2) Average Order Value (AOV)")
    print(aov)

    print("\n3) Monthly Revenue (first 12 rows)")
    print(monthly_revenue.head(12))

    print("\n4) Top 10 Countries by Revenue")
    print(top_countries)

    print("\n5) Top 10 Products by Revenue")
    print(top_products)

    # Chart: Monthly Revenue Trend
    monthly_revenue["month"] = monthly_revenue["month"].astype(str)
    monthly_revenue.plot(x="month", y="revenue", kind="line")
    plt.title("Monthly Revenue Trend")
    plt.xlabel("Month")
    plt.ylabel("Revenue")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("monthly_revenue_trend.png")
    plt.show()

if __name__ == "__main__":
    main()
