from load_csv import load
from pandas import DataFrame, Series
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator


def aff_life(data: DataFrame, country: str = "France") -> None:
    """
    Display the life expectancy projection for a given country.

    Parameters:
    data (DataFrame): The DataFrame containing life expectancy data.
    country (str): The name of the country to display data for.
        Default is "France".

    Returns:
    Series: A pandas Series containing
        the life expectancy data for the specified country.
    """
    try:
        assert isinstance(data, DataFrame), "Data must be of type: DataFrame"
        assert isinstance(country, str), "Country must be of type: str"
        indexed_data = data.set_index("country")
        assert (
            country.capitalize() in indexed_data.index
        ), f"Country {country} not found"
        row = indexed_data.loc[country.capitalize()]
        plt.plot(row)
        plt.title(f"{country} Life expectancy Projection")
        plt.ylabel("Life expectancy")
        plt.xlabel("Year")
        ax = plt.gca()
        ax.xaxis.set_major_locator(MultipleLocator(40))
        plt.show()
    except Exception as e:
        print(f"Error displaying country informations: {e}")


def main() -> None:
    """
    Main function to demonstrate the aff_life function.
    """
    data = load("life_expectancy_years.csv")
    aff_life(data)


if __name__ == "__main__":
    main()
