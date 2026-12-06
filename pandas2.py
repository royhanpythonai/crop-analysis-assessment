1
import pandas as pd 

df = pd.read_csv("Crop_recommendation.csv")
print(df)

2
print(df.head(10))

3
print(df.tail(5))

4
print(df.info)

5
print(df.columns)

6
print(df.info())

7
print(df.isnull())

8
print(df.duplicated().sum()) #to check if there are duplicated , to drop duplicated you do df.drop_duplicates

9
high_rainfall = df[df["rainfall"] > 100]
print(high_rainfall)

10
df.to_csv("cleaned_crop_data.csv")

11
the data set is an agricultural one, which has different conditions of land and everionment as well as the type of crops best suited to grow there, it can be used to infrom farmers of what crops they should plant in certain areas and what conditions those plants need