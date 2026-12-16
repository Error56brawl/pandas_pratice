# 2.1 Select product and total_amount_inr as a DataFrame. Then select total_amount_inr alone as a Series. Print both types.
# 2.2 Get the row at position 10 with iloc. Then set order_id as the index and get the row ORD10011 with loc.
# 2.3 Get the city of the 5th order using both loc and iloc.
# 2.4 Find all orders from Pune.
# 2.5 Find Pune AND Electronics AND discount of 10 or more.
# 2.6 Find Delivered or Returned orders with isin. Then find everything else with ~.
# 2.7 Find orders with a total between 5,000 and 20,000.
# 2.8 Find orders where the product contains "Chair" or "Desk".
# 2.9 Find customers aged 18 to 25 who paid by UPI.
# 2.10 Find the 10 biggest and 5 smallest orders using nlargest and nsmallest.
# 2.11 Rewrite 2.5 with query().
# 2.12 Select all columns ending with _inr. Then select all float columns.
# 2.13 Take rows 10 to 20 and columns customer_age to quantity. How many rows does loc give, and how many does iloc give?
# 2.14 (tricky) Filter the data, then compare result.loc[0] and result.iloc[0]. Explain, then fix it with reset_index.
# 2.15 Set discount_percent to 0 for Cancelled Laptop orders on a .copy(). Check that the original is unchanged.
# 2.16 Find orders that are Delivered but have no delivery_days. What does an empty result tell you?

import pandas as pd
data_base = pd.read_csv('./dsds/python/pandas_practice_ecommerce_500.csv')

#q1
temp1 = data_base[['product','total_amount_inr']]
temp2 = data_base['total_amount_inr']
print(type(temp1))     # <class 'pandas.DataFrame'>
print(type(temp2))     # <class 'pandas.series'>

#q2
row_10 = data_base.iloc[10]
indexed = data_base.set_index('order_id')
print(indexed.loc['ORD10011',:])

#q3
print(data_base.iloc[4,5])
print(data_base.loc[4,'city'])

#q4
print(data_base[data_base['city']=='Pune'])

#q5
print(data_base[(data_base['city']=='Pune') & (data_base['category']=='Electronics') & (data_base['discount_percent']>=10)])

#q6
mask = data_base["order_status"].isin(["Delivered", "Returned"])
print(data_base[mask])       
print(data_base[~mask])     
#isin means does the values exist in the given column it just replaces the == and | use of these for longer statements 

#q7
print(data_base[(data_base['total_amount_inr']>=5000) & (data_base['total_amount_inr']<=20000)])
print(data_base[data_base["total_amount_inr"].between(5000, 20000)])    #shorter way

#q8
print(data_base[(data_base['product']=='Office Chair') | (data_base['product']=='Desk')])
print(data_base[data_base["product"].str.contains("Chair|Desk")])   

#q9
print(data_base[(data_base['customer_age']>=18) & (data_base['customer_age']<=25) & (data_base['payment_method']=='UPI')])

#q10
ten_largest_order = data_base.nlargest(10,'total_amount_inr')
print(ten_largest_order)
five_smallest_order = data_base.nsmallest(5,'total_amount_inr')
print(five_smallest_order)

#q11
result = data_base.query('city=="Pune" & category=="Electronics" & discount_percent>=10')
print(result)

#q12
columns_ending_with_inr = data_base.filter(regex='inr$')
float_columns = data_base.select_dtypes(include="float")
print(columns_ending_with_inr)
print(float_columns)

#q13
temp1 = data_base.loc[10:20, 'customer_age':'quantity']
temp2 = data_base.iloc[10:20 ,3:10]
print(temp1,"\n")
print(temp2)
#iloc prints one less row compared to loc 

#q14
#refer the doc iloc and loc trap 

#q15
copy_data_base = data_base.copy()
mask = (copy_data_base['order_status'] == 'Cancelled') & (copy_data_base["product"] == "Laptop")
copy_data_base.loc[mask, 'discount_percent'] = 0

#q16
mask = (data_base["order_status"] == "Delivered") & data_base["delivery_days"].isnull()
print(mask.sum())      #this suggests that the rows with empty delivery dates are not recoreded in the data



