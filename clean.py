import json
import pandas as pd
from datacleaner import Cleaner

# --- Load Profiles ---
with open('data/profiles.json') as p:
   profiles = json.load(p)

profile = profiles['retail']  # Select the desired profile

df = pd.read_parquet("data/raw/olist_merged_raw.parquet")   
aliases = profile.get("column_aliases", {})                                                                          
df = df.rename(columns=aliases)                                                         
cleaner = Cleaner(profile=profile)
clean_df = cleaner.clean(df)                                                                                         
clean_df.to_parquet("data/cleaned/olist_cleaned.parquet", index=False)                                             
print(f"Done. Rows: {len(clean_df)}, Columns: {len(clean_df.columns)}") 

