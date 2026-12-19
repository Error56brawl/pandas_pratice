import pandas as pd
import numpy as np
data_base = pd.read_csv('./dsds/python/pandas_practice_ecommerce_500.csv')

#1 Sort by total (high to low). Then sort by category (A to Z), and by total (high to low) inside each category.
#2 Rank orders by total. Compare method='min' and method='dense' on ties.
#3 Create gross_amount and discount_amount_inr. Check that gross minus discount equals total_amount_inr (allow small rounding).
#3 Create price_band with pd.cut: Budget (under 1,000), Mid (1,000 to 5,000), Premium (above 5,000).
#5 Create 4 equal-sized total-amount groups with qcut. How is this different from cut?
#6 Create age_group: 18 to 25, 26 to 35, 36 to 50, 51 and above.
#7 Create is_high_value: True if the total is above the 90th percentile (np.where).
#8 Create order_priority with 3 conditions using np.select.
#9 Map order_status to numbers with map. Replace "Cash on Delivery" with "COD" using replace.
#10 Build a "city, state" label with apply(axis=1) and again with vectorised string addition. Time both.
#11 Remove _inr from the column names. Make every column name lowercase.
#12 Shrink the memory of the DataFrame using astype. Report the percentage saved.
#13 Make a new DataFrame without state and sales_channel and without Cancelled rows. The original must stay intact.
#14 Create total_clipped, which clips totals at the 99th percentile.
#15 Reorder columns so IDs come first and order_status comes last.
#16 (tricky) Create rating_label: "good" if rating is 4 or more, otherwise "bad". Missing ratings must stay missing. (Hint: what does NaN >= 4 return?)

#q1
temp_sort = data_base.sort_values(by = 'total_amount_inr' , ascending=False)
temp1_sort = data_base.sort_values(by='category')
data_base.sort_values(by=["category", "total_amount_inr"], ascending=[True, False])
# temp2_sort = data_base.sort_values(by='category').sort_values(by='total_amount_inr',ascending=False) for the second part this satement is wrong
#The second sort re-sorts everything by total. The category order is lost. The top rows are all Electronics only 
#because the biggest orders are Electronics. To sort by two columns, give a list:

#q2
temp_sort = data_base.sort_values(by = 'total_amount_inr')
print(temp_sort['total_amount_inr'].rank(method='dense', ascending=False)) #same value get the same rank but do not skip the rank after ties
print(temp_sort['total_amount_inr'].rank(method='min', ascending=False))  #same value get the same rank but skips the rank after ties

#q3
data_base["gross_amount"] = data_base["quantity"] * data_base["unit_price_inr"]
data_base["discount_amount_inr"] = data_base["gross_amount"] * data_base["discount_percent"] / 100

check = (data_base["gross_amount"] - data_base["discount_amount_inr"] - data_base["total_amount_inr"]).abs()
print(check.max())      # about 0.005, only rounding

#q4
data_base['price_band'] = pd.cut(data_base['unit_price_inr'] , bins = [-float('inf'),1000,5000,float('inf')], labels=['Budget','Mid','Premium'],right=False)
print(data_base[['unit_price_inr','price_band']])
#right = false will put the value of 1000 in the mid range 

#q5
data_base["total_quartile"] = pd.qcut(data_base["total_amount_inr"], 4, labels=["Q1", "Q2", "Q3", "Q4"]) 
#Split the orders into 4 groups by total amount, and make the groups equal in size the groups will be in sorted form 
pd.cut(data_base["total_amount_inr"], 4).value_counts(sort=False)

#q6
data_base["age_group"] = pd.cut(data_base["customer_age"], bins=[17, 25, 35, 50, 120], labels=["18-25", "26-35", "36-50", "51+"])

#q7
q90 = data_base["total_amount_inr"].quantile(0.90)
data_base["is_high_value"] = np.where(data_base["total_amount_inr"] > q90, True, False)

#q8
conditions = [
    data_base["order_status"] == "Cancelled",
    data_base["total_amount_inr"] >= 20000,
    data_base["total_amount_inr"] >= 5000,
]
choices = ["Cancelled", "High", "Medium"]
data_base["order_priority"] = np.select(conditions, choices, default="Low")
print(data_base["order_priority"].value_counts())
# np.where will take only one condition while np.select can take many conditions and choices at the same time 

#q9
print(data_base["order_status"].unique())       # look BEFORE you build the dictionary
status_map = {"Processing": 0, "Shipped": 1, "Delivered": 2, "Returned": 3, "Cancelled": 4}
data_base["status_code"] = data_base["order_status"].map(status_map)
print(data_base["status_code"].isnull().sum())  # must be 0

data_base["payment_method"] = data_base["payment_method"].replace("Cash on Delivery", "COD")

#q10 
label1 = data_base.apply(lambda row: f"{row['city']}, {row['state']}", axis=1) #apply method
label2 = data_base["city"] + ", " + data_base["state"] #vectorised 
#vectorised is faster compared to apply method 
#apply method make every time a new object for each iteration 

#q11
# data_base.columns = data_base.columns.str.replace('_inr', '', regex=False)
# data_base.columns = data_base.columns.str.lower()
# print(data_base.columns)
#commenting this cause the column name is changed for the original dataframe it can break the further codes if using these columns

#q12
df = data_base.copy()
before = df.memory_usage(deep=True).sum()

cats = ["category", "payment_method", "order_status", "sales_channel",
        "customer_segment", "city", "state", "product"]
df[cats] = df[cats].astype("category")
df["customer_age"] = df["customer_age"].astype("int16")
df["quantity"] = df["quantity"].astype("int8")
df[["unit_price_inr", "total_amount_inr", "discount_percent"]] = \
    df[["unit_price_inr", "total_amount_inr", "discount_percent"]].astype("float32")
df[["delivery_days", "customer_rating"]] = df[["delivery_days", "customer_rating"]].astype("Int8")

after = df.memory_usage(deep=True).sum()
print(f"saved {100 * (1 - after / before):.1f}%")

#q13
new_df = data_base.drop(columns=["state", "sales_channel"])
new_df = new_df[new_df["order_status"] != "Cancelled"]
print(data_base.shape, new_df.shape)      # (500, 18) -> (467, 16)

#q14
higher_ = data_base['total_amount_inr'].quantile(0.99)
data_base['total_clipped'] = data_base['total_amount_inr'].clip(upper = higher_)

#q15
id_cols = ["order_id", "customer_id"] #id includes both the ids not just 1
last_cols = ["order_status"]
middle = [c for c in data_base.columns if c not in id_cols + last_cols]
data_base = data_base[id_cols + middle + last_cols]

#q16
data_base['rating_label'] = pd.cut(data_base['customer_rating'] , bins = [-0.01,3,5] , labels = ['Bad','Good'])
print(data_base.loc[0:21 , ['customer_rating','rating_label']])
#NaN >= 4 is False, but pd.cut leves the Nan values hence for the bad the total of 326 (including Nan) dropped to 172

