import pandas as pd
import mysql.connector

# ==========================
# Database Connection
# ==========================

connection = mysql.connector.connect(

    host="localhost",
    user="root",
    password="Bhaskar741",
    database="smart_farmer"

)

cursor = connection.cursor()

# ==========================
# Read CSV File
# ==========================

df = pd.read_csv("market_prices_real_all.csv")

print("CSV Loaded Successfully")
print("Total Records :", len(df))

# ==========================
# Convert Date
# ==========================

df["price_date"] = pd.to_datetime(df["price_date"])

# ==========================
# Insert Data
# ==========================

query = """
INSERT INTO market_prices(

crop_name,
variety,
state,
district,
market_name,
min_price,
max_price,
modal_price,
unit,
price_date

)

VALUES(

%s,%s,%s,%s,%s,%s,%s,%s,%s,%s

)
"""

data = [

(
row.crop_name,
row.variety,
row.state,
row.district,
row.market_name,
row.min_price,
row.max_price,
row.modal_price,
row.unit,
row.price_date

)

for row in df.itertuples(index=False)

]

cursor.executemany(query, data)

count = len(data)

if count % 1000 == 0:

        print(count,"Records Imported...")

connection.commit()

cursor.close()

connection.close()

print("===================================")
print("Import Completed Successfully")
print("Total Imported :",count)
print("===================================")

