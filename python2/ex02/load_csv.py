import pandas as pd


def load(path: str) -> pd.DataFrame | None:
    """
    Load a CSV file into a pandas DataFrame.

    Parameters:
    path (str): The file path to the CSV file.

    Returns:
    pd.DataFrame | None: A DataFrame containing the data from the CSV file,
    or None if an error occurs.
    """
    try:
        assert isinstance(path, str), "Path must be a string"
        df = pd.read_csv(path)
        print(f"Loading dataset of dimensions {df.shape}")
        return df
    except Exception as e:
        print(f"Error loading CSV file: {e}")
        return None


def main() -> None:
    """
    Main function to demonstrate the load function.
    """
    print(load("life_expectancy_years.csv"))


if __name__ == "__main__":
    main()


# Expected output:
# $> python tester.py
# Loading dataset of dimensions (195, 302)
# country 1800 1801 1802 1803 ... 2096 2097 2098 2099 2100
# Afghanistan 28.2 28.2 28.2 28.2 ... 76.2 76.4 76.5 76.6 76.8
# ...
# $
