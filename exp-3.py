import pandas as pd
df=pd.read_csv("ML exercises.csv")
print(df)
#to print column names
print(df.columns)
#to print hape of the dataset
print(df.shape)
#to display datatype of each column
print(df.dtype)
f1=df[df["dept"]=="AIML"]
print(f1)
f1.to_csv("AIML_dept.csv",index=false)