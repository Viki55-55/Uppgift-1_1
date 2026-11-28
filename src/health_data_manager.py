from pathlib import Path

import pandas as pd


class HealthDataManager:
    """
    Den här klassen läser och validerar dataset: hälsodata

    - korrekta kolumner
    - korrekta datatyper
    - alla värden finns med eller finns det tomma values/rader eller duplikater
    """

    def __init__(self, file_path):
        """
        Spara sökvägen till indata filen samt ska en DataFrame som innehåller datan.

        """

        self.file_path = Path(file_path)
        self.dataframe = None


    def load_data(self):
        """
        Läser in CSV-filen och returnerar en DataFrame.

        Ett tydligt felmeddelande visas om filen inte finns.
        """

        if not self.file_path.exists():
            raise FileNotFoundError(
                f"Datafilen kunde inte hittas: {self.file_path}"
            )

        self.dataframe = pd.read_csv(self.file_path)

        return self.dataframe


    def validate_columns(self):
        """
        Kontrollerar att datasetet innehåller nödvändiga kolumner.

        Returnerar True om samtliga kolumner finns.
        """

        if self.dataframe is None:
            raise ValueError(
                "Datan måste läsas in innan kolumnerna kontrolleras."
            )

        required_columns = [
            "id",
            "age",
            "sex",
            "height",
            "weight",
            "systolic_bp",
            "cholesterol",
            "smoker",
            "disease"
        ]

        missing_columns = []

        for column in required_columns:
            if column not in self.dataframe.columns:
                missing_columns.append(column)

        if missing_columns:
            raise ValueError(
                f"Följande kolumner saknas: {missing_columns}"
            )

        return True


    def get_missing_values(self):
        """
        Räknar antalet saknade värden i varje kolumn.
        """

        if self.dataframe is None:
            raise ValueError(
                "Datan måste läsas in först."
            )

        missing_values = self.dataframe.isna().sum()

        return missing_values


    def get_duplicates(self):
        """
        Returnerar duplicerade rader.

        Om inga dubbletter finns returneras en tom DataFrame.
        """

        if self.dataframe is None:
            raise ValueError(
                "Datan måste läsas in först."
            )

        duplicated_rows = self.dataframe[
            self.dataframe.duplicated(keep=False)
        ]

        return duplicated_rows


    def clean_data(self):
        """
        Skapar en rensad kopia av datasetet.

        Duplicerade rader tas bort. Saknade värden tas inte bort
        automatiskt eftersom olika analyser kan behöva olika kolumner.
        """

        if self.dataframe is None:
            raise ValueError(
                "Datan måste läsas in först."
            )

        cleaned_data = (
            self.dataframe
            .drop_duplicates()
            .copy()
        )

        return cleaned_data