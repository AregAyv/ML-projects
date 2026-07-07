import pandas as pd
import ssl
import numpy as np


# Fix for potential SSL issues
ssl._create_default_https_context = ssl._create_unverified_context

# Dataset URL
url = "https://raw.githubusercontent.com/nethajinirmal13/Training-datasets/main/airbnb.csv"
df = pd.read_csv(url)

# Professor's check
print(f"Dataset loaded with {df.shape[0]} rows and {df.shape[1]} columns.")

#=============================================================================
#Problem 1
neighbourhood_listing = df.groupby('neighbourhood_full').aggregate(total_listings=('listing_id', 'count'))
neighbourhood_listing.head()

#=============================================================================
#Problem 2
df_copy = df.copy()
df_copy['price'] = df_copy['price'].str[:-1]
df_copy['price'] = pd.to_numeric(df_copy['price'])

avg_price = df_copy.groupby('room_type')['price'].mean()
avg_price_sorted = avg_price.sort_values(ascending=False)
avg_price_sorted.head()

#=============================================================================
#problem 3
top_hosts = df.groupby(['host_id', 'host_name']).count()
top_hosts.head()

#=============================================================================
#problem 4
summary = df_copy.groupby('neighbourhood_full')["price"].aggregate([max, min, np.median])
summary.head()

#=============================================================================
#problem 5
df_most_talked = df.groupby('neighbourhood_full')['number_of_reviews'].count().sort_values(ascending=False)
df_most_talked.head(1)

#=============================================================================
#Problem 6
manhattan_df = df[df['neighbourhood_full'].str.contains('Manhattan')]
avg_availability_manhattan = manhattan_df.groupby('neighbourhood_full')['availability_365'].mean()

#=============================================================================
#Problem 7
df_7 = df_copy.groupby('neighbourhood_full').aggregate(avg_price=('price', 'mean'), 
                                                               total_reviews=('number_of_reviews', 'count'))
df_7.head()

#=============================================================================
#Problem 8
df_8 =  df_copy.groupby('neighbourhood_full').aggregate(avg_price=('price', 'mean'), 
                                                               avg_reviews=('number_of_reviews', 'mean'))

df_8 =df_8.sort_values(by=['avg_price', 'avg_reviews'], ascending=[True, False])
df_8.head()

#=============================================================================
#Problem 9
def fileter_func1(x):
    return x['total_listings'] > 100

df_9 = df_copy.groupby('neighbourhood_full').aggregate(total_listings=('listing_id', 'count'), avg_price=('price', 'mean'))
df_9 = df_9.groupby('neighbourhood_full').filter(fileter_func1)
df_9.head()

#=============================================================================
#Problem 10
def fileter_func2(x):
    return x['total_listings'].count() > 10

df_10 = df_copy.copy()
df_10['revenue'] = df_10['price'] * df_10['number_of_reviews']


df_10 = df_10.groupby(['host_id', 'host_name']).aggregate(avg_price=('price', 'mean'),
                                                          total_revenue=("revenue", "sum"),
                                                          total_listings=('price', 'count'))


df_10 = df_10.groupby(['host_id', 'host_name']).filter(fileter_func2)
df_10.head()



