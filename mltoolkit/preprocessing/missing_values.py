import pandas as pd

def fill_mean(df, column):
    df[column].fillna(df[column].mean(), inplace=True)
    return df

def fill_median(df, column):
    df[column].fillna(df[column].median(), inplace=True)
    return df

def fill_mode(df, column):
    df[column].fillna(df[column].mode()[0], inplace=True)
    return df

def missing_report(df):
    report = pd.DataFrame({
        "Missing Count": df.isnull().sum(),
        "Missing Percent": round(df.isnull().mean()*100,2)
    })
    return report