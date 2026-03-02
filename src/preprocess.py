import pandas as pd

def load_data():
    train = pd.read_csv("data/Train.csv")
    test = pd.read_csv("data/TestSet.csv")
    dates = pd.read_csv("data/Sample_Collection_Dates.csv")

    # Test haina dates, tunai-merge
    test = test.merge(dates[["ID", "start_date", "end_date"]], on="ID", how="left")

    # Convert to datetime
    train["start_date"] = pd.to_datetime(train["start_date"], errors="coerce")
    test["start_date"] = pd.to_datetime(test["start_date"], errors="coerce")

    for df in [train, test]:
        df["year"] = df["start_date"].dt.year
        df["month"] = df["start_date"].dt.month
        df["day"] = df["start_date"].dt.day
        df.drop(columns=["start_date", "end_date"], inplace=True)

    return train, test


def split_features_targets(train):
    # Example: all soil nutrient columns as targets
    target_cols = ['Al', 'B', 'Ca', 'C_organic', 'C_total', 'Cu', 
                   'electrical_conductivity', 'Fe', 'Mg', 'Mn', 'N', 
                   'ph', 'P', 'K', 'Na', 'S', 'Zn']
    
    X = train.drop(columns=target_cols + ['ID'], errors='ignore')
    y = train[target_cols]
    return X, y, target_cols