import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df=pd.read_csv('orders_1000_analysis.csv')
print(df.head())
print(df.info())
print(df.shape)
print(df.columns)
print(df.dtypes)
print(df.isnull().sum())
print(df.tail())
print(df.duplicated().sum())
print(df.index)
for col in df:
    print(col)

#overall sales perfomence (compani ke salse ka overall solutin kaise dehna hha)
# ======= overrall analyse

#TOTAL REVENUE KTNA KA COMPNI KA
total_rev=df["Final_Amount"].sum()
print("total amaunt of sales")
print(total_rev)   
#TOTAL ORDER KITNE AYE 
total_order=df["Order_ID"].unique()
print("total order in a compani")
print(total_order)
#KITNE PRODUCT SALES HUE
total_prod=df["Quantity"].sum()
print("total products")
print(total_prod)

#AVERAGE ORDER VAALUES KITNI HA YE PAT LAGANA HA
# ISKO NIKLNE KE LIYE HAM TOTAL AMOUNT KO TOTAL ODER SE DIVIDE KAR DENGE
avg_order=df["Final_Amount"].sum()/df["Order_ID"].nunique()
print("total average order")
print(avg_order)

#AVERAGE SELLING PRICE KYA HA
#hame pata lagana ha ki compani ne average ek product kitne upaye me sale kiya

avg_sall=df["Gross_Amount"].sum()/df["Quantity"].sum()# gross amunt=quntity*unit price
print("average selling price per product")
print(avg_sall)

#TOTAL DISCOUNT KITNA HA 
total_disc=df["Discount_Amount"].sum()
print("total discount amount ")
print(total_disc)

#DIFFERANCE BETBEEN NET SALES AND GROSS SALSE
#pata lagan ha ki company ke discunt dene par company sales amount me kitna differance aya
gross_amount=df["Gross_Amount"].sum()
net_amount=df["Final_Amount"].sum()#net=gross_amount-differanc
diff=gross_amount-net_amount
print("differance between gross and net sales")
print(gross_amount)
print(net_amount)
print(diff)

#======product analysis========
#top 10 salse product #quntity ke hishab se ki kon sa product kitene matra me bika ha 
top_10_pro=(df.groupby("Product")["Quantity"].sum().sort_values(ascending=False).head(10))
print("top 10 product acording to its price")
print(top_10_pro)

#last 10 product 
last_10_pro=(df.groupby("Product")["Quantity"].sum().sort_values(ascending=True).head(10))
print("last 10 product acording to its price")
print(last_10_pro)

#kishproduct se sabse zyada revenue aya
top_pro=(df.groupby("Product")["Final_Amount"].sum().sort_values(ascending=False).head(10))
print("top 10 prodect by revnue")
print(top_pro)
print("top product ")
print(top_pro.idxmax())
print(top_pro.max())
#top 10 prodect kon se ha jinka avrarage salling price sabse zyada ha
avg_pro_price=(df.groupby("Product").apply(lambda x:x["Gross_Amount"].sum()/x["Quantity"].sum()).sort_values(ascending=False).head(10))
print("top 10 product by avrrage salling price")
print(avg_pro_price)

#kish product ka revenue sabse zyada hua ha 
product_rev=(df.groupby("Product")["Final_Amount"].sum().sort_values(ascending=False).head(10))
print("total revenue per product top 10")
print(product_rev)
print(product_rev.idxmax())
#q 11 kish product ki quantity sabse zyada ha
product_qun=(df.groupby("Product")["Quantity"].sum().sort_values(ascending=False))
print("top product acordinng its quantity")
print(product_qun.head(10)) 
print(product_qun.idxmax())

#product ki month wise sales
monthly_pro_salse=(df.groupby(["Product","Month"])["Quantity"].sum().unstack(fill_value=0))
print("moth wish total quantity me salse")
print(monthly_pro_salse)

#=======COTEGORY ANALYSIS==================
#KIAH COTEGORY KI SALSE SABSE ZYADA HUI HA Q=14
cote_salse=(df.groupby("Category")["Final_Amount"].sum().sort_values(ascending=False))
print("cotegory wise salse")
print(cote_salse)
print(cote_salse.idxmax())
print(cote_salse.max())
print(cote_salse.tail(1))
# #graph
# plt.figure(figsize=(10,5))
# sns.barplot(
#     x=cote_salse.index,
#     y=cote_salse.values
# )
# plt.title("revenue by cotegory")
# plt.xlabel("category")
# plt.ylabel("total revenue")
# plt.xticks(rotation=45)
# plt.tight_layout()
# plt.savefig("salse_cotecory_rev.png")
# plt.show()

#which product has highest quantity sold
cote_salse=(df.groupby("Category")["Quantity"].sum().sort_values(ascending=False))
print("quantity of salse category data")
print(cote_salse)
# #graph
# plt.figure(figsize=(10,5))
# sns.barplot(
#     x=cote_salse.index,
#     y=cote_salse.values
# )
# plt.title("quantity sold  by cotegory")
# plt.xlabel("category")
# plt.ylabel("total revenue")
# plt.xticks(rotation=45)
# plt.tight_layout()
# plt.savefig("cotecory_quantity.png")
# plt.show()

#which category has the highest average order value
#kis cotegory me ek order par average revenue sabse  zyada mila ha
cote_avg=(df.groupby("Category").agg(      #agg ek sath bahut sare mathematics caluculation karne ke liye use hota ha
    total_revenue=("Final_Amount","sum"),
    total_order=("Order_ID","nunique")
))
cote_avg["Average_order_value"]=(cote_avg["total_revenue"]/cote_avg["total_order"])
print(cote_avg)

# #graph
# plt.figure(figsize=(10,5))
# sns.barplot(
#     x=cote_avg.index,
#     y=cote_avg["Average_order_value"].values
# )
# plt.title("average order value by cotegory")
# plt.xlabel("category")
# plt.ylabel("total revenue")
# plt.xticks(rotation=45)
# plt.tight_layout()
# #plt.savefig("salse_cotecory_rev.png")
# plt.show()

#revenue contybution persentage
#ame pata karna ha kitotal company revenuenme har category ka kitna persentage contrybution ha
cote_rev=df.groupby("Category")["Final_Amount"].sum()
total_rev=df["Final_Amount"].sum()
cotegory_conti=(cote_rev/total_rev)*100

cotegory_conti=cotegory_conti.sort_values(ascending=False)
print("cotegory contrybution")
print(cotegory_conti)

# #graph
# plt.figure(figsize=(8,8))
# plt.pie(cotegory_conti.values,
#         labels=cotegory_conti.index,
#         autopct="%1.1f%%",
#         startangle=90)
# plt.title("cotegory wise revenue contrybution")
# plt.tight_layout()
# plt.savefig("cotegory contrybution.png")
# plt.show()

#kis cotegory me sabse zyada produc sall hue
cotegory_pro_salse=(df.groupby("Category")["Quantity"].sum().sort_values(ascending=False))
print("category wise quantity")
print(cotegory_pro_salse)
#graph
# plt.figure(figsize=(10,5))
# sns.barplot(
#     x=cotegory_pro_salse.index,
#     y=cotegory_pro_salse.values
# )
# plt.title("quantity sells by cotegory")
# plt.xlabel("category")
# plt.ylabel("total quantity")
# plt.xticks(rotation=45)
# plt.tight_layout()
# plt.savefig("quantity.png")
# plt.show()    

#=======city analysis=============
#Q =19 WHICH CIY GENERATES THE HIGHEST REVENUE
city_rev=(df.groupby("City")["Final_Amount"].sum().sort_values(ascending=False).head(10))
print("highest revenue bali city")
print(city_rev)
#graph
# plt.figure(figsize=(10,5))
# sns.barplot(
#     x=city_rev.index,
#     y=city_rev.values
# )
# plt.title("city revenues")
# plt.xlabel("city")
# plt.ylabel("total revenue")
# plt.xticks(rotation=45)
# plt.tight_layout()
# plt.savefig("city_rev.png")
# plt.show()

#kis city se sbse zyada order aye
city_order=(df.groupby("City")["Order_ID"].nunique().sort_values(ascending=False).head(10))
print("order from citys")
print(city_order)
#graph
# plt.figure(figsize=(10,5))
# sns.barplot(
#     x=city_order.index,
#     y=city_order.values
# )
# plt.title("city orders")
# plt.xlabel("city")
# plt.ylabel("total revenue")
# plt.xticks(rotation=45)
# plt.tight_layout()
# plt.savefig("city_order.png")
# plt.show()

#which city has highest /or whicg has lowest quantity or product sales
city_quantity=(df.groupby("City")["Quantity"].sum().sort_values(ascending=False).head(10))
print("product quantity salse")
print(city_quantity)
city_quantity_low=(df.groupby("City")["Quantity"].sum().sort_values(ascending=True).head(10))
print(city_quantity_low)
# #graph
# plt.figure(figsize=(10,5))
# sns.barplot(
#     x=city_quantity.index,
#     y=city_quantity.values
# )
# plt.title("quantity")
# plt.xlabel("city")
# plt.ylabel("total revenue")
# plt.xticks(rotation=45)
# plt.tight_layout()
# plt.savefig("city_quantity.png")
# plt.show()

#which city has the highest average value
average_city_rev=(df.groupby("City").agg(
    total_rev=("Final_Amount","sum"),
    total_order=("Order_ID","nunique")
))
average_city_rev["Average_order_valuse"]=(average_city_rev["total_rev"]/average_city_rev["total_order"])
average_city_rev=average_city_rev.sort_values("Average_order_valuse",ascending=False)
print(average_city_rev)

#city wise contrybution kitna tha company se total revenue me
city_rev=(df.groupby("City")["Final_Amount"].sum().sort_values(ascending=False))
total_rev=df["Final_Amount"].sum()
city_conit=(city_rev/total_rev)*100
city_conit=city_conit.sort_values(ascending=False)
print("city contrybution")
print(city_conit)

#graph
# plt.figure(figsize=(8,8))
# plt.pie(city_conit.values,
#         labels=city_conit.index,
#         autopct="%1.1f%%",
#         startangle=90)
# plt.title("city contrybution")
# plt.tight_layout()
# #plt.savefig("city contrybution.png")
# plt.show()

#which city has the lowest revenue
city_low_revenue=city_rev.sort_values(ascending=True)
print(city_low_revenue)
print("lowerst revenue city")
print(city_low_revenue.head(1))

#kon se product kis city me zyzda sell hote ha
prod_city=(df.groupby(["City","Product"])["Quantity"].sum().sort_values(ascending=False).head(10))
print("city wise product sells")
print(prod_city)

#graph
# plt.figure(figsize=(10,5))
# sns.barplot(
#     x=prod_city.index,
#     y=prod_city.values
# )
# plt.title("product city wise sells")
# plt.xlabel("city")
# plt.ylabel("total sells")
# plt.xticks(rotation=45)
# plt.tight_layout()
# #plt.savefig("city_quantity.png")
# plt.show()

#========TIME BASED ANALISYS  SAMAY KE SATH SALES KA PATTERN SAMJNA ========
#kish month me sabse zyada evenue mila
month_rev=(df.groupby("Month")["Final_Amount"].sum().sort_values(ascending=False))
print("month wise revenue ")
print(month_rev)

# graph
# plt.figure(figsize=(10,5))
# sns.barplot(
#     x=month_rev.index,
#     y=month_rev.values
# )
# plt.title("month wise revenue")
# plt.xlabel("month")
# plt.ylabel("total revenue")
# plt.xticks(rotation=45)
# plt.tight_layout()
# plt.savefig("month_rev.png")
# plt.show()
#lowers month ke liye
low_sells=month_rev.idxmin()
low_sells_num=month_rev.min()
print("month wise lowers sells")
print(low_sells)
print("lowers sell number")
print(low_sells_num)
#month wise revenue trand
monthly_trand=(df.groupby("Month")["Final_Amount"].sum())
print(monthly_trand)
#graph
# plt.figure(figsize=(12,5))
# sns.lineplot(
#     x=monthly_trand.index,
#     y=monthly_trand.values
# )
# plt.title("month wise revenue trand")
# plt.xlabel("month")
# plt.ylabel("revenue")
# plt.xticks(rotation=45)
# plt.grid(True)
# plt.tight_layout()
# plt.savefig("MONTH REVENUE TEAND.PNG")
# plt.show()
#dailysalse trand kya ha
date_salse=df.groupby("Date")["Final_Amount"].sum()#.sort_values(ascending=False)
print("date wise salse revenue")
print(date_salse)

#salse time ke sath increace ho raha hs ya decrice ho raha ha
#graph
# plt.figure(figsize=(10,5))
# sns.lineplot(
#     x=date_salse.index,
#     y=date_salse.values,
#     marker="o"
# )
# plt.title("revenue analise increse or dicreise")
# plt.xlabel("date")
# plt.ylabel("total revenue")
# plt.xticks(rotation=45)
# plt.tight_layout()
# #plt.savefig("month_rev.png")
# plt.show()

#==daily salse ===Q27
daily_salse=(df.groupby("Date")["Final_Amount"].sum())
print("daily salse analysis")
print(daily_salse)

# #graph
# daily_salse=daily_salse.sort_index()
# weekly_avg=daily_salse.rolling(
#     window=7,
#     min_periods=1
# ).mean()

# plt.figure(figsize=(12,5))
# sns.lineplot(
#     x=daily_salse.index,
#     y=daily_salse.values
# )
# plt.title(" daily revenue trand(7 day moving average)")
# plt.xlabel("date")
# plt.ylabel("revenue")
# plt.xticks(rotation=45)
# plt.grid(True)
# plt.tight_layout()
# #plt.savefig("DAILY REVENUE TEAND.PNG")
# plt.show()

#are salse increasing or dicriging over time

monthly_growth=(monthly_trand.pct_change()*100).fillna(0)
print("month wise revenue groth (%):")
print(monthly_growth)
# #graph
# plt.figure(figsize=(12,5))
# sns.barplot(
#     x=monthly_growth.index,
#     y=monthly_growth.values
# )
# plt.axhline(0,color="black",linewidth=1)
# plt.title("month wise revenue growth")
# plt.xlabel("month")
# plt.ylabel("growth persentage(%)")
# plt.xticks(rotation=45)
# plt.tight_layout()
# plt.savefig("month salse growth.PNG")
# plt.show()

#which month has highest number of order
monthly_order=(df.groupby("Month")["Order_ID"].nunique().sort_values(ascending=False))
print("monthly orders:")
print(monthly_order)
print("hoghest monthly order")
print(monthly_order.head(1))

# #graph
# plt.figure(figsize=(12,5))
# sns.barplot(
#     x=monthly_order.index,
#     y=monthly_order.values
# )
# plt.title("month wise orders")
# plt.xlabel("month")
# plt.ylabel("total orders")
# plt.xticks(rotation=45)
# plt.tight_layout()
# plt.savefig("month wise orders.PNG")
# plt.show()


#======DISCOUNT ANALYSIS=======
#Q 30 COMPANY NE TOTAL KITNA DISCOUNT DIYA====
total_disc=df["Discount_Amount"].sum()
print("ttotal discount given by company")
print(total_disc)
print(f"Total Discount:₹{total_disc:,.2f}")

#==which product gets the highest discount===
product_disc=(df.groupby("Product")["Discount_Amount"].sum()).sort_values(ascending=False)
print("product wise discount")
print(product_disc)

print("highest dicount product")
print(product_disc.head(1))

#graph
#graph
# plt.figure(figsize=(12,5))
# product_disc=product_disc.head(10)
# sns.barplot(
#     x=product_disc.index,
#     y=product_disc.values
# )
# plt.title("product wise discount")
# plt.xlabel("product")
# plt.ylabel("total discount(₹)")
# plt.xticks(rotation=45)
# plt.tight_layout()
# plt.savefig("product wise discount.PNG")
# plt.show()

#==which category gets the highest discont===
category_disc=(df.groupby("Category")["Discount_Amount"].sum().sort_values(ascending=False))
print("category wise discount")
print(category_disc)
print("highest discount ")
print(category_disc.head(1))

# #graph
# plt.figure(figsize=(12,5))
# product_disc=product_disc.head(10)
# sns.barplot(
#     x=category_disc.index,
#     y=category_disc.values
# )
# plt.title("category wise discount")
# plt.xlabel("category")
# plt.ylabel("total discount(₹)")
# plt.xticks(rotation=45)
# plt.tight_layout()
# plt.savefig("category wise discount.PNG")
# plt.show()

#==WHICH CITY GETS THE HIGHEST DISCOUNT===
city_disc=(df.groupby("City")["Discount_Amount"].sum().sort_values(ascending=False))
print("city wise discount")
print(city_disc)
print("highest discount city")
print(city_disc.head(1))

# #graph
# plt.figure(figsize=(12,5))
# city_disc=city_disc.head(10)
# sns.barplot(
#     x=city_disc.index,
#     y=city_disc.values
# )
# plt.title("city wise discount")
# plt.xlabel("city")
# plt.ylabel("total discount(₹)")
# plt.xticks(rotation=45)
# plt.tight_layout()
# plt.savefig("city wise discount.PNG")
# plt.show()

# AVERAGE DISCOUNT PERSENTAGE BY CATEGOTY
category_avg_disc=(df.groupby("Category")["Discount_Amount"].mean().sort_values(ascending=False))
print("category average discount")
print(category_avg_disc)

# #graph
# plt.figure(figsize=(12,5))
# category_avg_disc=category_avg_disc.head(10)
# sns.barplot(
#     x=category_avg_disc.index,
#     y=category_avg_disc.values
# )
# plt.title("category average  discount")
# plt.xlabel("category")
# plt.ylabel("total discount(₹)")
# plt.xticks(rotation=45)
# plt.tight_layout()
# plt.savefig("average discount.PNG")
# plt.show()

#discount and final amonut revenu relesionshiph
disc_rev_corr=df[["Discount_Amount","Final_Amount"]].corr()
print(disc_rev_corr)

#HIGH DISCOUNT ORDERS KA REVENUE KITNA HA
high_disc_order=df[df["Discount_Amount"]>=20]
high_disc_rev=high_disc_order["Final_Amount"].sum()
print("high discount order revenues")
print(high_disc_rev)

print("high discount order revenue:")
print(high_disc_order["Order_ID"].nunique())

# Q 36 average quantity per order kitne hai
avg_quantiy_per_order=(
    df["Quantity"].sum()/df["Order_ID"].nunique()
)
print("average quantity per order")
print(avg_quantiy_per_order)

# Q 37/38 HIGHEST VALUE ORDER 
order_revenue=(df.groupby("Order_ID")["Final_Amount"].sum().sort_values(ascending=False))
print("order reveue highest amount")
print(order_revenue.head(1))
print("lowers order value kitni ha")
print(order_revenue.tail(1))
print("lowers order value kitni ha")
order_revenue=(df.groupby("Order_ID")["Final_Amount"].sum().sort_values(ascending=True))
print(order_revenue.head(1))

# TOTAL NUMBER OF PRODUCTS SOLD
total_pro_sold=df["Quantity"].sum()
print("total product sold:",total_pro_sold)

# KISH ORDER ME SABSE ZYADA DISCOUNT DIYA AYA HA
order_dis=(
    df.groupby("Order_ID")["Discount_Amount"].sum().sort_values(ascending=False)
)
print("highest order discount")
print(order_dis.head(1))

# #top 10 order discount graph
# top_10_dis=order_dis.head(10).reset_index()

# plt.figure(figsize=(10,5))
# sns.barplot(data=top_10_dis,
#             x="Order_ID",
#             y="Discount_Amount")

# plt.title("order wise discount:")
# plt.xlabel("orderid")
# plt.ylabel("discount")
# plt.xticks(rotation=45)
# plt.tight_layout()
# plt.savefig("order_wise_discount.png")
# plt.show()


#  MODULE =8 BUSINESS REOMMENDETIONS
#Q 40 KIS PRODUCT KA STOCK BADHNA CHAHIYE
pro_stock=(df.groupby("Product")["Quantity"].sum().sort_values(ascending=False))
print("product wise total quantity")
print(pro_stock.head(10))
# #graph
# pro_stock=pro_stock.head(10)
# plt.figure(figsize=(10,5))
# sns.barplot(

#     x=pro_stock.index,
#     y=pro_stock.values
# )
# plt.title("product wise quantity")
# plt.xlabel("product")
# plt.ylabel("quantity")
# plt.xticks(rotation=45)
# plt.tight_layout()
# plt.savefig("product_quantity.png")
# plt.show()

#KISH PRODUCT ME PERFOMENCE BADANA CHAHIYE Q 41
prod_per=(df.groupby("Product")["Quantity"].sum().sort_values(ascending=True).head(10))
print("capany can increse product performencr in this products")
print(prod_per)

# #graph
# prod_per=prod_per.head(10)
# plt.figure(figsize=(10,5))
# sns.barplot(

#     x=prod_per.index,
#     y=prod_per.values
# )
# plt.title("product wise quantity")
# plt.xlabel("product")
# plt.ylabel("quantity")
# plt.xticks(rotation=45)
# plt.tight_layout()
# plt.savefig("product_quantity_increse.png")
# plt.show()


#KISH CITY ME MARKETIN BADANI CHAHIYE
city_mareting=(df.groupby("City")["Final_Amount"].sum().sort_values(ascending=True).head(10))
print("in city me marketing badani chahiye ")
print(city_mareting)

# #graph
# city_mareting=city_mareting.head(10)
# plt.figure(figsize=(10,5))
# sns.barplot(

#     x=city_mareting.index,
#     y=city_mareting.values
# )
# plt.title("city marketing graph")
# plt.xlabel("city")
# plt.ylabel("amount")
# plt.xticks(rotation=45)
# plt.tight_layout()
# plt.savefig("city_marketing_increse.png")
# plt.show()

#KISH CATEGORY ME CAMPANY KO FOCUSH KARNA CHAHIYE
cateory_focush=(df.groupby("Category")["Final_Amount"].sum().sort_values(ascending=True).head(10))
print("category campny can focush")
print(cateory_focush)

#graph
# cateory_focush=cateory_focush.head(10)
# plt.figure(figsize=(10,5))
# sns.barplot(

#     x=cateory_focush.index,
#     y=cateory_focush.values
# )
# plt.title("category focush increase graph")
# plt.xlabel("category")
# plt.ylabel("amount")
# plt.xticks(rotation=45)
# plt.tight_layout()
# plt.savefig("category_focush_increse.png")
# plt.show()


#KYA DISCOUNT STRAGY CHANGE KARNI CHAHIYE
dis_analyse=(df.groupby("Discount").agg({"Final_Amount":"sum",
                                         "Order_ID":"nunique"}).sort_values("Discount"))
print(dis_analyse)



plt.figure(figsize=(10,5))
sns.barplot(

    x=dis_analyse.index,
    y=dis_analyse["Final_Amount"]
)
plt.title("discount vs total revenue")
plt.xlabel("discount")
plt.ylabel("amount")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("discount_staery.png")
plt.show()

