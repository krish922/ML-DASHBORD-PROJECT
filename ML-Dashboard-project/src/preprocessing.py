import pandas as pd
from regex import T
from sklearn.preprocessing import StandardScaler
from sympy import true 

def load_data(path):
    df = pd.read_csv(path,sep="\t")
    return df

def basic_info(df):
    print("shape:",df.shape)
    print("\nColumns:\n,df.columns")
    print("\nMissing values:\n",df.isnull().sum())

def handle_missing(df):
    df ["Income"] = df["Income"].fillna(df["Income"].median())
    return df    

def select_features(df):
    features = df[[
        "Income", "MntWines", "MntFruits", "MntMeatProducts", "MntFishProducts", "MntSweetProducts", "MntGoldProds"]]
    return features

def scale_data(X):
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    return X_scaled