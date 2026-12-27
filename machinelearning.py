import pandas as pd 
import numpy as np
import matplotlib as plt
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import joblib

df = pd.read_csv("cleaned_crop_data.csv")

# X = df[["N", "P", "K", "temperature", "humidity", "ph", "rainfall"]]
# #X = df.drop("label", axis= 1)
# y = df["label"]

# X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# #training data is using 80% of the dataset to teach the model how to recognize patterns in the features while test is using 20% of the dataset to evaluate how well the model is as making predictions

# model = RandomForestClassifier()


# model.fit(X_train, y_train)

# predictions = model.predict(X_test)

# results = pd.DataFrame({"actual value": y_test.values,"predictions": predictions})
# print(results.head(10))

# accuracy = accuracy_score(y_test, predictions)
# print("accruracy is", accuracy)

# cr = classification_report(y_test, predictions)
# print(cr)

# cm = confusion_matrix(y_test, predictions)
# print(cm)

# new_data = pd.DataFrame({
#     "N": [90],
#     "P": [42],
#     "K": [43],
#     "temperature": [20.8],
#     "humidity": [82],
#     "ph": [6.5],
#     "rainfall": [202]
# })
# new_prediction = model.predict(new_data)
# print("recommended crop", new_prediction)

# # it using the patterns from the training segment to make a prediction when tested
# # sacving the model, install joblib from requirement.txt
# joblib.dump(model, "crop_predictor.pkl")
# print("model saved succesfully")

# print(df.corr(numeric_only = True))
correlation = df.drop(columns=["label"]).corr()
print(correlation)

#print(df.groupby(["label","ph"])["rainfall"].agg(["mean", "sum", "count", "min", "max"]))

# print("for ph")
# print(df.groupby("label")["ph"].agg(["mean", "sum", "count", "min", "max"]))
# print("for rainfall")
# print(df.groupby("label")["rainfall"].agg(["mean", "sum", "count", "min", "max"]))
# print("for humidity and temperature")
# print(df.groupby("label")["humidity"].agg(["mean", "sum", "count", "min", "max"]))
# print(df.groupby("label")["temperature"].agg(["mean", "sum", "count", "min", "max"]))
# print("for minerals")
# print(df.groupby("label")["P"].agg(["mean", "sum", "count", "min", "max"]))
# print(df.groupby("label")["K"].agg(["mean", "sum", "count", "min", "max"]))
# print(df.groupby("label")["N"].agg(["mean", "sum", "count", "min", "max"]))

# print(df["rainfall"].corr(df["ph"]))
# print(df["rainfall"].corr(df["humidity"]))
# print(df["N"].corr(df["P"]))
# print(df["N"].corr(df["K"]))