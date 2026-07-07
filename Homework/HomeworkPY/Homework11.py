
import ssl
import numpy as np
import pandas as pd

# This tells Python to ignore SSL certificate errors
ssl._create_default_https_context = ssl._create_unverified_context


# Now your code will work!
url = "https://raw.githubusercontent.com/datasets/airport-codes/refs/heads/main/data/airport-codes.csv"
df = pd.read_csv(url)



#Classwork problem 1
US_df = df[((df.iso_country == 'US') & (df.type == 'large_airport'))]

print(US_df[['name', 'municipality', 'elevation_ft']])

large_airport_number = np.sum(df.type == 'large_airport')
print(large_airport_number)

#Classwork problem 2
sub_section = df.iloc[1000:1501]

eu_high_alt = df[(df['continent'] == 'EU') & (df['elevation_ft'] > 2000)]

selected_airport = df.loc[[1200, 1300, 1400], ['name', 'iso_region']]

#Classwork problem 3
df = df.set_index('ident')
df.loc[['KLAX', 'KSFO']]

closed_ca = df[
    (df['iso_region'] == 'US-CA') &
    (df['type'] == 'closed')
]

print(f'Closed airports in CA: {closed_ca}')

df.loc[df.index[0:10], 'elevation_ft'] = 0

missing_gps = df[(df['iso_region'] == 'US-CA') & (df['type'] == 'medium_airport') & (df['gps_code'].isna())]
print(f'CA medioum airports with missing gps code: {missing_gps}')


#Problem 1
Brazil_heliport_mask = (df['iso_country'] == 'BR') & (df['type'] == 'heliport')
Brazil_heliport = df[Brazil_heliport_mask]

print(Brazil_heliport[['name', 'municipality']])

Brazil_heliport_count = Brazil_heliport.shape[0]
print(f'Number og heliports in Brazil is: {Brazil_heliport_mask}')

#Problem 2
first_500 = df.loc[df.index[0:500]]

SA_small_airports = first_500[(first_500['continent'] == 'SA') & (first_500['type'] == 'small_airport')]

print(SA_small_airports[['municipality', 'coordinates']])

#Problem 3
ch_high_alt = df[(df['continent'] == 'CH') & (df['elevation_ft'] > 4000)]
ch_high_alt.loc[ch_high_alt.index[0:3], 'elevation_ft'] = 0

#Problem 4
GB_airports = df[(df['iso_country'] == 'GB') & (df['type'] == 'medium_airport')]

Missing_gps_GB = GB_airports.loc[GB_airports['gps_code'].isna()]
print(Missing_gps_GB[['name', 'iso_region']])

#Problem 5
df = df.set_index('ident')
print(df.loc[['EGLL', 'RJTT', 'LFPG']])

closed_JP = df[(df['iso_country'] == 'JP') & (df['type'] == 'closed')]
print(closed_JP)