import pandas as pd
import os


def extract_data(file_path):
    """Extract data from a CSV file."""
    try:
        df = pd.read_csv(file_path)
        print(f"Data extracted successfully from {file_path}")
        print(f"Extracted data shape: {df.shape}")
        print(df.head())
        return df.to_json(orient="records")
    except Exception as e:
        print(f"Error extracting data: {e}")
        return None


def transform_data(data_json):
    """Transform the data by performing basic cleaning."""
    try:
        # JSON -> DataFrame
        df = pd.read_json(data_json, orient="records")

        df = df.dropna()
        df = df.applymap(lambda x: x.upper() if isinstance(x, str) else x)

        print("Data transformed successfully")
        return df.to_json(orient="records")
    except Exception as e:
        print(f"Error transforming data: {e}")
        return None


def load_data(data_json, output_csv_path):
    """Load the transformed data to a CSV file."""
    try:
        # JSON -> DataFrame
        df = pd.read_json(data_json, orient="records")

        df.to_csv(output_csv_path, index=False)
        print(f"Data loaded successfully to {output_csv_path}")
    except Exception as e:
        print(f"Error loading data: {e}")

if __name__ == "__main__":
    current_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(current_dir, 'data', 'cryto50_metadata.csv')

    try:
        data = extract_data(file_path)

        if data is not None:
            transformed_data = transform_data(data)

            if transformed_data is not None:
                output_dir = os.path.join(current_dir, 'output')
                os.makedirs(output_dir, exist_ok=True)

                output_csv_path = os.path.join(
                    output_dir,
                    'transformed_crypto_metadata.csv'
                )

                load_data(transformed_data, output_csv_path)
                print("ETL process completed successfully ✅")

    except Exception as e:
        print(f"Error in ETL process: {e}")