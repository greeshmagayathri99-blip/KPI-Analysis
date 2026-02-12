print("Script started...")
import sqlite3
import pandas as pd

EXCEL_PATH = "Data/Online Retail.xlsx"
DB_PATH = "online_retail.db"
TABLE_NAME = "transactions"

def main():
    # 1) Load Excel file
    df = pd.read_excel(EXCEL_PATH)

    # 2) Basic cleanup (realistic for BA work)
    #    - Remove rows without CustomerID
    #    - Remove cancelled invoices (InvoiceNo starting with 'C')
    df = df.dropna(subset=["CustomerID"])
    df = df[~df["InvoiceNo"].astype(str).str.startswith("C")]

    # 3) Create Revenue column
    df["Revenue"] = df["Quantity"] * df["UnitPrice"]

    # 4) Save into SQLite database
    conn = sqlite3.connect(DB_PATH)
    df.to_sql(TABLE_NAME, conn, if_exists="replace", index=False)

    # 5) Add indexes (faster SQL queries)
    conn.execute("CREATE INDEX IF NOT EXISTS idx_invoice ON transactions(InvoiceNo);")
    conn.execute("CREATE INDEX IF NOT EXISTS idx_date ON transactions(InvoiceDate);")
    conn.execute("CREATE INDEX IF NOT EXISTS idx_customer ON transactions(CustomerID);")
    conn.commit()
    conn.close()

    print(f" Loaded {len(df):,} rows into '{DB_PATH}' table '{TABLE_NAME}'")

if __name__ == "__main__":
    main()
