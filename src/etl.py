import pandas as pd


def load_customers(file_path):
    """
    Load customer records from a CSV file.#
    """

    df = pd.read_csv(file_path)

    print(f"Loaded {len(df)} customer records")

    return df


def main():

    file_path = "data/customers.csv"

    customers = load_customers(file_path) 

    print(customers.head())


if __name__ == "__main__":
    main()
