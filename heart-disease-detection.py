# import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import imblearn
# import xgboost as xgb

# Loading the data
data = pd.read_csv("heart_data.csv") # 2283 rows, 14 columns

# Dropping the source column
data = data.drop(columns = ["source"])

# Binary Variables:
# - target (1 for presence of heart disease, 0 for absence)
# - sex (1 for male, 0 for female)
# - fbs (1 for high fasting blood sugar, 0 for normal)
# - exang (1 for exercise-induced angina, 0 for no angina)

# Categorical Variables:
# - cp (chest pain type)
# - restecg (resting electrocardiographic results)
# - slope (the slope of the peak exercise ST segment)
# - ca (number of major vessels colored by fluoroscopy)
# - thal (thalium stress test)

# Continuous Variables:
# - age
# - trestbps (resting blood pressure)
# - chol (serum cholesterol)
# - thalach (maximum heart rate observed)
# - oldpeak (ST depression induced by exercise)

# Checking for missing values
# NOTE: the most missing values occur in ca (1672) and thal (1547)
# TODO: handle missing values
# print(data.isnull().sum())

# Checking for duplicates
# print(data.duplicated().sum()) # 0

# Viewing parts of the data
# print(data.head())
# print(data.describe())
# print(data["oldpeak"].unique())
# print(data["oldpeak"].min())
# print(data["oldpeak"].max())

# Dropping near-constant features
# TODO: VarianceThreshold

# Creating histograms/boxplots of the continuous features to check for outliers
# TODO

# Creating a bar chart of the proportion of 1s (and sample size n) for each level of a categorical predictor
# TODO

# Conducting Pearson chi-square tests for categorical predictors
# This tests independence between non-negative numerical or categorical features and a binary target
# TODO

# Creating a correlation matrix of the continuous features only to check for multicollinearity
# TODO

# Modeling the data using XGBoost
# TODO

# Modeling the data using Random Forests
# TODO

# Evaluating the models
