import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
customers = pd.read_csv("../data/customers.csv")
products = pd.read_csv("../data/products.csv")
sales = pd.read_csv("../data/sales.csv")
print("first 5 values")
print(customers.head())

print(products.head())

print(sales.head())
print("info of data types,columns ,rows")

print(customers.info())

print(products.info())

print(sales.info())
print("null values")
print(customers.isnull().sum())

print(products.isnull().sum())

print(sales.isnull().sum())
print("fill null values with unknown for text and 0 numeric ")
customers["name"] = customers["name"].fillna("Unknown")

customers["city"] = customers["city"].fillna("Unknown")

products["product_name"] = products["product_name"].fillna("Unknown")

products["category"] = products["category"].fillna("Unknown")

sales["amount"] = sales["amount"].fillna(0)
print("how many duplicate values are there in table")
print(customers.duplicated().sum())
print (products.duplicated().sum())
print(sales.duplicated().sum())
print("removed duplicates")
customers = customers.drop_duplicates()
products=products.drop_duplicates()
sales=sales.drop_duplicates()
print("for merging the tables similar to the joins,and even forien keys in sql")
sales_data=sales.merge (customers,on="customer_id")
sales_data=sales_data.merge(products,on="product_id")
print("printing the sales_data ")
print(sales_data.head())
print("sum of the sales.amount as total_sales as sql here.sum()to find sum of the amount")
total_sales=sales_data["amount"].sum()
print(total_sales)
print("city wise sales by grouping by cities and sum of the amount of cities ")
city_sales=sales_data.groupby("city")["amount"].sum()
print(city_sales)
print("here for finding top products first it groups the products with amount then sum the amount and the sort the values in descending")
top_products=sales_data.groupby(
    "product_name"
)["amount"].sum()
top_products=top_products.sort_values(
    ascending=False
)
print(top_products)
print("require top 3 products similar to limit 3 here .head(3)")
print(top_products.head(3))
print("printing second highest product using iloc like array indexing 0,1,2...")
top_products_df=top_products.reset_index()
print(top_products_df.iloc[1])
top_products.plot(kind="bar")
plt.title("top prouct sales")
plt.xlabel("products")
plt.ylabel("sales")
plt.show()
print("\n printing the top customers")
top_customers=sales_data.groupby("name")["amount"].sum().sort_values(ascending=False)
print(top_customers)
print(top_customers.head(3))
sales_data["sale_date"]=pd.to_datetime(sales_data["sale_date"])
monthly_sales=sales.groupby(sales_data["sale_date"].dt.month)["amount"].sum()
print(monthly_sales)
#for day .dt.day for day_name .dt.day_name() for month name .dt.month_name() for month name and day name() ( brackets will be there)
city_product=sales_data.groupby(["city","product_name"])["amount"].sum()
print(city_product)
sales_data.to_csv("clean_sales_data.csv", index=False)
print(sales_data["city"].value_counts())
print(sales_data.sort_values(
    by ="amount",
    ascending=False
))
print(sales_data.groupby(["city","product_name"]
)["amount"].sum())
print("pivot table")
city_product_sales=pd.pivot_table(
    sales_data,
    values="amount",
    index="city",
    columns="product_name",
    aggfunc="sum",
    fill_value=0

)
print(city_product_sales)
city_product_sales.plot(
    kind='bar'
)
plt.title("cityvs product sales")
plt.xlabel("city")
plt.ylabel("sales")
plt.show()

print("segment for customers using function and apply for making for every customer")
customer_sales=sales_data.groupby("name")["amount"].sum()
def segment(amount):
    if amount>=70000:
     return"VIP"
    elif amount>=25000:
        return "Gold"
    elif amount>=15000:
        return "Silver"
    else:
        return "Bronze"
customer_segment=customer_sales.apply(segment)
print(customer_segment)
segment_count=customer_segment.value_counts()
segment_count.plot(kind="bar")
plt.title("segment count")
plt.xlabel("segment")
plt.ylabel("no .of customers")
plt.show()
segment_count.plot(kind="pie",autopct="%1.1f%%")
plt.title("Segment of Customers")
plt.show()
customer_rank=customer_sales.rank(ascending=False)
print(customer_rank)
#for increasing  amount with gst 1.18
print("amount with gst")
sales_data["amount_with_gst"]=sales_data["amount"].apply(lambda x:x*1.18)
print(
    sales_data[
        ["amount","amount_with_gst"]
        ]
        )
print("group by vs crosstab vs pivot tables regarding city vs product ")
city_vs_product=sales_data.groupby(
    ["city","product_name"]).size()
print(city_vs_product)
city_vs_product_using_pandas=pd.crosstab( sales_data["city"],
                                         sales_data["product_name"]
                                         )
print(city_vs_product_using_pandas)
city_vs_product_using_pivot_table=pd.pivot_table(
    sales_data,
    index="city",
    columns="product_name",
    aggfunc="size",
    fill_value=0

)
#in cross tab we wont use count or size and in pivot table we can use count also but when we use values column to count it if it is not there so we used size 
print(city_vs_product_using_pivot_table)
print("mean")
print(sales_data["amount"].mean())
#for typical amount or customer we use the median 
print("median")
print(sales_data["amount"].median())
#mode is used for which one is most frequently and it gives only one output not like value_counts it gives output as ranking 
print("mode")
print(sales_data["product_name"].mode())
#for getting the maximum amount
print("max")
print(sales_data["amount"].max())
print("min")
print(sales_data["amount"].min())
#for getting the only highest owest these two are used but when we want ranking output then sort_values with n rankings also with sort_values
print(sales_data["amount"].describe())
#for gettig every sales and detail regarding mumbaiusing loc beacuse we coloum 
print("details of city mumbai")
print(sales_data.loc[sales_data["city"]=="Mumbai"])
#for indexing it is like head(5) if we only one row iloc[1] till 5 then iloc[:5] in this slicing alos will be there
print("printing rows using iloc")
print(sales_data.iloc[:5])
print(sales_data.iloc[5:10])
#using of std standard deviation tells is the customer,product .. performance consistent or to know is it predictable or not and again it says risk or safe high std risk 
print("std")
print(sales_data["amount"].std())
#for std squared version is variance 
print(sales_data["amount"].var())
#co-relation it says the relation ship between product demand and ads with sales again like sales with offers if +1 strong positive and 0 means no relation if -1 then negative relation shoul stop 
print("co relation")
#print(sales_data["amount"].corr(sales_data["quantity"])) if want to find relation for two rows
print(sales_data.corr())































































































































































































































