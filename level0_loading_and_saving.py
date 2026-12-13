#q1_load_with_pathlib.py
#Load the file with pathlib so it works from any folder. Print the shape.
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
csv_path = BASE_DIR / "pandas_practice_ecommerce_500.csv"  

data_base = pd.read_csv(csv_path)
print(data_base.shape)        # (500, 18)
#__file__ is the full path of the running script.
# Path(...) turns that text into a path object.
# .resolve() makes it a full absolute path.
# .parent is the folder containing the script, here ...\dsds\python.
# BASE_DIR / "file.csv" joins the folder and the file name. The / works on Windows, Mac and Linux.
# .shape gives (rows, columns), so (500, 18).


#q2 - loading only some columns not all 
#Load only order_id, order_date, product, quantity, total_amount_inr
cols = ["order_id", "order_date", "product", "quantity", "total_amount_inr"]
new_table = pd.read_csv(csv_path, usecols=cols)



#q3 - loading only limited rows and a range of rows (first 50 rows and from 100 to 200)
first_50 = pd.read_csv(csv_path, nrows=50)
rows_100_200 = pd.read_csv(csv_path, skiprows=range(1, 101), nrows=101)



#q4 - parseing the datatime during the load time setting one of the columns as the index column
d = pd.read_csv(csv_path, parse_dates=["order_date"], index_col="order_id")



#q5 - loading with the desired data type and checking the memory difference 
base = pd.read_csv(csv_path)
print("default:", base.memory_usage(deep=True).sum())

cat_cols = ["customer_segment", "city", "state", "product", "category","payment_method", "order_status", "sales_channel"]
small = pd.read_csv(csv_path, dtype={"customer_age": "int16", **{c: "category" for c in cat_cols}})
print("optimised:", small.memory_usage(deep=True).sum())


#q6-  Save the Delivered orders as CSV (no index), Excel (Delivered and Returned on two sheets) and Parquet. Compare the file sizes.
out = BASE_DIR / "output"
out.mkdir(exist_ok=True)                         # create the folder if missing

delivered = data_base[data_base["order_status"] == "Delivered"]
returned  = data_base[data_base["order_status"] == "Returned"]

delivered.to_csv(out / "delivered.csv", index=False)

with pd.ExcelWriter(out / "orders.xlsx") as writer:
    delivered.to_excel(writer, sheet_name="Delivered", index=False)
    returned.to_excel(writer, sheet_name="Returned", index=False)

delivered.to_parquet(out / "delivered.parquet", index=False)

for name in ["delivered.csv", "orders.xlsx", "delivered.parquet"]:
    print(name, (out / name).stat().st_size, "bytes")



#q7 - loading with pyarrow engine and pyarrow backends
data_base_pyarrow = pd.read_csv('./dsds/python/pandas_practice_ecommerce_500.csv' , engine='pyarrow' , dtype_backend='pyarrow')
print(data_base_pyarrow.info())

