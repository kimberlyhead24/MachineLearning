import pandas as pd

def draw_sample(df, n=3, seed=42):
    # Take a random sample of n rows from a DataFrame.
    # df   : any pandas DataFrame   (required type)
    # n    : how many rows you want (your chosen name)
    # seed : random_state for reproducibility (your chosen name)
    
    return df.sample(n=n, replace=False, random_state=seed)


if __name__ == "__main__":

    data = pd.DataFrame({
        "feature1": [1, 2, 3, 4, 5],
        "feature2": [10, 20, 30, 40, 50],
        "target": [0, 1, 0, 1, 0],
    })
    sample = draw_sample(data)
    print(sample.iloc[:, -3:])