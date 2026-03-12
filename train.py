import pandas as pd
import os
url = "iris.csv"
df=pd.read_csv(url,header=None)
print(df.head())
