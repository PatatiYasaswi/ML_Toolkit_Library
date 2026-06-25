from sklearn.preprocessing import StandardScaler
from sklearn.preprocessing import MinMaxScaler

def standard_scale(df, columns):
    scaler = StandardScaler()
    df[columns] = scaler.fit_transform(df[columns])
    return df

def minmax_scale(df, columns):
    scaler = MinMaxScaler()
    df[columns] = scaler.fit_transform(df[columns])
    return df