from sklearn.preprocessing import LabelEncoder
import pandas as pd

def label_encode(df, column):
    le = LabelEncoder()
    df[column] = le.fit_transform(df[column])
    return df

def one_hot_encode(df, column):
    return pd.get_dummies(df, columns=[column])