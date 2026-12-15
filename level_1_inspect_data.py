# 1.1 Show the first 7 rows, the last 3, and 10 random rows (fix random_state).
# 1.2 How many rows, columns and cells? List each column with its dtype.
# 1.3 Use info(). Which columns do not have their proper type yet?
# 1.4 Run describe() for the numeric columns and for the text columns.
# 1.5 How many unique customers, products and cities are there? Show order_status as counts and as percentages.
# 1.6 Find the mean, median and std of total_amount_inr. Why are mean and median so different? Check skew().
# 1.7 Which order has the highest total, and which the lowest? Print the full rows.
# 1.8 Find the 50th, 90th, 95th and 99th percentiles of unit_price_inr. What does the jump tell you?
# 1.9 Split the columns into numeric and non-numeric using select_dtypes.
# 1.10 Which column uses the most memory?
# 1.11 Build the correlation matrix. Which pair is strongest, and is it surprising? (tricky: explain why)
# 1.12 Find the most common payment method and the most common city.


import pandas as pd
data_base = pd.read_csv('./dsds/python/pandas_practice_ecommerce_500.csv')


#q1
#first seven rows
print(data_base.head(7))
#last three rows
print(data_base.tail(3))
fixed random 10 rows 
print(data_base.sample(10, random_state=42)) # a set of fixed random rows can be obtained by setting the random_state parameter to a specific value
#for eg random_state = 10 will have another set of random values 

#q2
dimension = data_base.shape
print("Number of rows:", dimension[0])
print("Number of columns:", dimension[1])
print("Number of cells:", dimension[0]*dimension[1])
print(data_base.dtypes)

#q3
print(data_base.info())
#can change the dtype of the columns: category,payment_method,order_status,payment_method
# order date to date time 
#delvery date to int64

#q4
numeric_columns = data_base.select_dtypes(include=['number'])
print(numeric_columns.describe())

text_columns = data_base.select_dtypes(include=['str'])
print(text_columns.describe())


#q5
number_of_customers = data_base['customer_id'].nunique()
print("Number of unique customers:", number_of_customers)

number_of_cities = data_base['city'].nunique()
print("Number of unique cities:", number_of_cities)

number_of_product = data_base['product'].nunique()
print("Number of unique products:", number_of_product)

order_status_counts = data_base['order_status'].value_counts(normalize=True)*100 
print(order_status_counts)

# .nunique() : It tells you how many different/distinct values exist in a column excluding missing values by default.
#if we use .nunique(dropna=False) it will include missing values as well
# .value_counts() : It tells you how many times each value occurs in a column


#q6
total_amount = data_base['total_amount_inr'].sum()
print("Total amount of all orders:", total_amount)

mean_total_amount = data_base['total_amount_inr'].mean()
print("Mean total amount of all orders:", mean_total_amount)

median_total_amount = data_base['total_amount_inr'].median()
print("Median total amount of all orders:", median_total_amount)

std_total_amount = data_base['total_amount_inr'].std()
print("Standard deviation of total amount of all orders:", std_total_amount)


#q7
highest_total_amount = data_base['total_amount_inr'].max()
lowest_total_amount = data_base['total_amount_inr'].min()

print(data_base.loc[data_base['total_amount_inr'] == highest_total_amount])
print(data_base.loc[data_base['total_amount_inr'] == lowest_total_amount])


#q8
print(data_base["unit_price_inr"].quantile([0.5, 0.9, 0.95, 0.99]))

#q9
numeric_columns = data_base.select_dtypes(include=['int', 'float'])
non_numeric_columns = data_base.select_dtypes(exclude=['int', 'float'])

#q10
print(data_base.memory_usage(deep=True).idxmax())  # Maximum memory usage of a single column gives the column name
print(data_base.memory_usage(deep=True).max()) #.max() gives the maximum memory usage of a single column in bytes


#q11
corr = data_base.corr(numeric_only=True)
print(corr.round(2)) #this will give a matrix of correlation in terms of decimal lying between -1 to 0 and 0 to 1
# 1-> go in same direction  (highest)
# 0 -> no patterm
#-1 -> go in oppsite direction (highest)

#q12
number_of_cities = data_base['city'].value_counts().idxmax() 
print(number_of_cities)


