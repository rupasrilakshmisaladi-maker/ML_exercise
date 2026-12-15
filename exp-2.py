import pandas as pd
df=pd.DataFrame({
    "rollno":[101,102,103,104,105],
    "name":["a","b","c","d","e"],
    "dept":["IT","CSE","AIML","AIML","IT"],
    "mark":[60,35,43,56,78],
    "DOB":pd.to_datetime(['2002-12-06','2001-08-25','2005-12-06','2002-07-25','2003-07-23'])
})
print(df)
#for print sample 5 records
print(df.head(3))
