import kagglehub
import pandas as pd
import numpy as np
# Download latest version
path = kagglehub.dataset_download("yashdev01/spotify-tracks-dataset")

print("Path to dataset files:", path)
df_spotify = pd.read_csv(path+'/spotify-tracks-dataset.csv')

# Record Label Metadata (For Problem 5)
label_data = pd.DataFrame({
    'label_name': ['Sony Music', 'Universal Music', 'Warner Music', 'Independent'],
    'country_hq': ['USA', 'USA', 'USA', 'Global'],
    'prestige_score': [9.5, 9.8, 9.2, 8.0]
})

#==================================================================
#Problem 1
df_spotify.drop_duplicates(subset='track_id', inplace=True)
contains_love = df_spotify['track_name'].str.contains('Love', case=False)

df_1 = df_spotify[contains_love]
avg_popularity = df_1['popularity'].mean()
print(f'average popularity: {avg_popularity:.2f}')

#==================================================================
#Problem 2
df_2 = df_spotify.copy()

df_2['main_artist'] = df_spotify['artists'].str.split(';').str.get(0)

track_count = df_2.groupby('main_artist').aggregate(number_of_tracks=('track_id', 'count'))
track_count.head()

#==================================================================
#Problem 3
df_3 = df_spotify.copy()

df_3['is_remix'] = df_3['track_name'].str.contains('remix', case=False)
pv_1 = df_3.pivot_table(index='is_remix', 
                        values=['danceability', 'energy'],
                          aggfunc='mean')
pv_1.rename(columns={'danceability': 'Average danceability', 
                     'energy': 'Average energy'}, 
                     inplace=True)
pv_1.head()

#==================================================================
#Problem 4

df_4 = df_spotify.copy()
df_4['title_length'] = df_4['track_name'].str.len()

df_4['title_length'] = pd.cut(df_4['title_length'], 
                      bins=[0, 15, 40, float('inf')],
                      labels=['Short', 'Medium', 'Long'])

popularity = df_4.groupby('title_length')['popularity'].mean()
popularity.head()

#==================================================================
#Problem 5
df_5 = df_spotify.copy()

is_acoustic_mask = (df_5['album_name'].str.contains('Acoustic', case=False)) | (df_5['track_genre'] == 'acoustic')
df_5['is_acoustic'] = is_acoustic_mask

df_5['lable_assignment'] = np.where(df_5['is_acoustic'], 'Independent', 'Universal Music')

df_merged = pd.merge(df_5, label_data, left_on='lable_assignment', right_on='label_name', how='left')

pv_2 = df_merged.pivot_table(index='is_acoustic', 
                             values=['track_id', 'prestige_score'],
                               aggfunc={'track_id': 'count', 'prestige_score': 'mean'})

pv_2.rename(columns={'track_id': 'Number of Tracks', 
                     'prestige_score': 'Avergare prestige score'}, 
                     inplace=True)
pv_2.head()