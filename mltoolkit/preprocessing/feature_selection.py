from sklearn.feature_selection import VarianceThreshold

def variance_filter(df, threshold=0.0):
    selector = VarianceThreshold(threshold)
    selector.fit(df)
    return df[df.columns[selector.get_support()]]

def correlation_filter(df, threshold=0.8):
    corr_matrix = df.corr().abs()

    upper = corr_matrix.where(
        __import__('numpy').triu(
            __import__('numpy').ones(corr_matrix.shape),
            k=1
        ).astype(bool)
    )

    drop_cols = [
        col for col in upper.columns
        if any(upper[col] > threshold)
    ]

    return df.drop(columns=drop_cols)