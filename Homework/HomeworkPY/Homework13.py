import pandas as pd
import numpy as np
import seaborn as sns
import ssl

ssl._create_default_https_context = ssl._create_unverified_context

# Load the Seaborn version
df = sns.load_dataset('titanic')

# Port Metadata for Merging (Problem 7 & 10)
port_info = pd.DataFrame({
    'port_code': ['C', 'Q', 'S'],
    'country': ['France', 'Ireland', 'United Kingdom'],
    'port_full_name': ['Cherbourg', 'Queenstown', 'Southampton']
})

#Problem 1
df_1 = df.pivot_table(index='sex', 
                      columns='pclass', 
                      values='class', 
                      aggfunc='count')
df_1.head()

#Problem 2
df_2 = df.pivot_table(index='embark_town', 
                      columns='class', 
                      values='fare', 
                      aggfunc=['mean', 'max'])

df_2 = df_2.rename(columns={'mean': 'avg_fare', 
                            'max': 'max_fare'})
df_2.head()

#Problem 3
df_3 = df.copy()
df_3['is_child'] = (df_3['age'] < 18)

survive_rate = df_3.pivot_table(index='is_child', 
                                columns='sex', 
                                values='survived', 
                                aggfunc='mean')
survive_rate.head()

#Problem 4
classes_1_and_3 = df[df['pclass'] != 2]

df_4 = classes_1_and_3.pivot_table(index='who', 
                                   columns='class', 
                                   values='fare', 
                                   aggfunc='mean')
df_4.head()

#Problem 5
df_5 = df.copy()
df_5['family_size'] = df_5['sibsp'] + df_5['parch'] + 1

survive_rate_2 = df_5.pivot_table(index='family_size', 
                                  columns='pclass', 
                                  values='survived', 
                                  aggfunc='mean')
survive_rate_2.head()

#Problem 6
age = pd.cut(df['age'], [0, 15, 60, 100])

df_6 = df.pivot_table(index='sex',
                      columns=[age],
                      values='survived',
                      aggfunc='mean')
df_6.head()

#Problem 7
df_merged = df.merge(port_info,
                     left_on="embarked",
                     right_on="port_code",
                     how="left")

df_7 = df_merged.pivot_table(index='country',
                             columns='pclass',
                             values='age', 
                             aggfunc='mean')
df_7.head()

#Problem 8
filtered_df = df[df["deck"].notna()]

df_8 = filtered_df.pivot_table(index='deck',
                               columns='survived',
                               values='age',
                               aggfunc='count',
                               margins=True)
df_8.head()

#Problem 9
df_9 = df.copy()
df_9['travel_type'] = np.where(df_9['alone'], 'Solo', 'With Family')

survive_rate_3 = df_9.pivot_table(index='travel_type', 
                                  columns='pclass', 
                                  values=['survived', 'fare'],
                                  aggfunc='mean')

survive_rate_3 = survive_rate_3.rename(columns={'fare': 'Average Fare',
                                        'survived': 'Survival Rate'})
survive_rate_3.head()

#Problem 10
df_10 = df_merged[df_merged['fare'] != 0]

pivot = df_10.pivot_table(index=['country', 'sex'],
                          values=['survived', 'fare', 'age'],
                          aggfunc={'survived': 'sum',
                                  'fare': 'mean',
                                  'age': 'max'})

pivot = pivot.rename(columns={'age': 'Maximum Age',
                              'fare': 'Average Fare',
                              'survived': 'Number of Survivors'})
pivot.head()



