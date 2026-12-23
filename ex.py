import numpy as np
import pandas as pd 
import matplotlib.pyplot as plt
import seaborn as sns

data=pd.read_csv('fa1_student_performance.csv')
df=pd.DataFrame(data)
print(df,df.info())
print(df.isna().sum())
miscol=[]
for col in df.columns:
    if  df[col].isnull().sum():
        miscol.append(col)
print(miscol)
a=df.select_dtypes(include='str').columns
print(a)
df=df.fillna(df.mean(numeric_only=True))
print(df.info())