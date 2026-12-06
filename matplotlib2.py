import pandas as pd 
import matplotlib.pyplot as plt 
df = pd.read_csv("cleaned_crop_data.csv")

#1
crop_count = df["label"].value_counts()
plt.figure(figsize = (12, 6))
print(crop_count)
# plt.bar(crop_count, color = "red")
crop_count.plot(kind = "bar", color = "red")
plt.title("number of record for crops")
plt.xlabel("crop type")
plt.ylabel("no of records")
plt.savefig("crop_bar_graph.png")
plt.show()
#the bars are all equal in size because we have the same number of crops


#2
plt.figure(figsize =(8, 5))
plt.hist(df["rainfall"], bins=20, color= "blue", edgecolor= "black")
plt.title("rainfall distribution")
plt.xlabel("rainfall (mm)")
plt.ylabel("frequency")
plt.savefig("rainfall_distribution.png")
plt.show()
# the highest rainfall is aroung 340mm to just below 350mm


#3
top_5_crops = df["label"].value_counts().head(5)
plt.figure(figsize=(8,8))
plt.pie(top_5_crops, labels= top_5_crops.index, autopct = "%1.1f%%")
plt.title("top_5_crops")
plt.savefig("top_5_crops.png")
plt.show()
# the top 5 are maize, rice, chickpeas,pidgeon peas and kidney beans