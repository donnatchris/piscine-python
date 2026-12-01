from load_csv import load
from pandas import DataFrame
import matplotlib.pyplot as plt
from matplotlib.ticker import EngFormatter


def convert_quantity(quantity: int | float | str) -> float:
    """
    Convert a quantity represented as an integer, float,
    or string with suffixes

    Parameters:
    quantity (int | float | str): The quantity to convert. It can be an integer
    or float representing the quantity,
    or a string with suffixes 'k', 'M', 'B', or 'G'.

    Returns:
    float: The converted quantity as a float.

    Raises:
    ValueError: If the quantity is an empty string.
    TypeError: If the quantity is not an int, float, or str.
    """
    if isinstance(quantity, int | float):
        return float(quantity)
    if isinstance(quantity, str):
        q = quantity.strip()
        if not q:
            raise ValueError("Quantity cannot be empty")
        match quantity[-1]:
            case "k":
                return float(quantity[:-1]) * 1000
            case "M":
                return float(quantity[:-1]) * 1000000
            case "B" | "G":
                return float(quantity[:-1]) * 1000000000
            case _:
                return float(quantity)
    raise TypeError(f"Invalid quantity type: {type(quantity)}")


def aff_pop(data: DataFrame, countries: list[str]) -> None:
    """
    Display the population projection for the specified countries
    using matplotlib.

    Parameters:
    data (DataFrame): A pandas DataFrame containing population data
        with 'country' as one of the columns.
    countries (list[str]): A list of country names
        for which to display the population projection.

    Raises:
    AssertionError: If the data is not a DataFrame
        or if countries is not a list of strings.
    ValueError: If a specified country is not found in the DataFrame.
    """
    try:
        assert isinstance(data, DataFrame), "Data must be of type: DataFrame"
        assert (
            isinstance(countries, list)
            and len(countries) > 0
            and all(isinstance(country, str) for country in countries)
        ), "Countries must be a list of strings"
        indexed_data = data.set_index("country")
        _, ax = plt.subplots()
        for country in countries:
            assert (
                country in indexed_data.index
            ), f"Country {country} not found"
            row = (indexed_data.loc[country])
            ax.plot(
                row.index.astype(int),
                row.map(convert_quantity),
                label=country
                )
        ax.legend()
        ax.set(
            title="Population Projection",
            xlabel="Years",
            xlim=(1800, 2050),
            xticks=range(1800, 2051, 40),
            ylabel="Population",
        )
        ax.yaxis.set_major_formatter(EngFormatter(sep=""))
        plt.show()
    except Exception as e:
        print(f"Error displaying population informations: {e}")


def main() -> None:
    """
    Main function to demonstrate the aff_pop function.
    """
    data = load("population_total.csv")
    countries = ["France", "Belgium"]
    aff_pop(data, countries)


if __name__ == "__main__":
    main()
