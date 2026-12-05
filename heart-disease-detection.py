import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import imblearn
# import xgboost as xgb

# Loading the data
data = pd.read_csv("heart.csv")
# print(data.head())

# Binary Variables: sex, fbs, exang, target
# Integer Variables: age, cp, trestbps, restecg, thalach, oldpeak, slope, ca, thal
# Double Variables: trestbps, chol, thalach, oldpeak
# print(data["slope"].unique())

# Checking for missing values
# print(data.isnull().sum()) # 0 missing values

# Checking for duplicates
print(data.duplicated().sum()) # 723

# Analyzing the data
# print(data.describe())
# TODO

# Modeling the data
# TODO

# Evaluating the models
# TODO
