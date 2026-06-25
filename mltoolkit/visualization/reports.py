def dataset_summary(df):

    summary = {
        "Rows": df.shape[0],
        "Columns": df.shape[1],
        "Missing Values":
            df.isnull().sum().sum(),
        "Duplicates":
            df.duplicated().sum()
    }

    return summary

def column_summary(df):
    return df.describe(include="all")