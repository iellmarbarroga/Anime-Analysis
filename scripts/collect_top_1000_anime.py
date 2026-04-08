import requests
import pandas as pd
import time

# Pull top 1000 anime (40 pages x 25)
anime_list = []

for page in range(1, 41):
    url = f"https://api.jikan.moe/v4/top/anime?page={page}"
    response = requests.get(url)
    data = response.json()
    anime_list.extend(data['data'])
    time.sleep(0.5)
    print(f"Page {page} done — {len(anime_list)} anime collected")

df_top_anime = pd.DataFrame(anime_list)
df_top_anime.to_csv('top_1000_anime.csv', index=False)