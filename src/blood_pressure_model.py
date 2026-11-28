"""
Modul för enkla och multipla regressionsmodeller.
"""

import pandas as pd

from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split


class BloodPressureModel:
    """
    Skapar regressionsmodeller för systoliskt blodtryck.
    """

    def __init__(
        self,
        data: pd.DataFrame,
        random_state: int = 42
    ):
        """
        Spara datasetet och seed-värdet.

        Parameters
        ----------
        data : pd.DataFrame
            Datasetet som ska användas av modellerna.

        random_state : int
            Seed-värde som gör uppdelningen reproducerbar.
        """

        self.data = data
        self.random_state = random_state

        # Modell för enkel linjär regression.
        self.simple_model = LinearRegression()

        # Modell för multipel linjär regression.
        self.multiple_model = LinearRegression()

        # Behålls för att den befintliga regressionsgrafen ska fungera.
        self.model = self.simple_model

    def simple_regression(
        self,
        feature_column: str = "age",
        target_column: str = "systolic_bp",
        test_size: float = 0.20
    ) -> dict:
        """
        Genomför en enkel linjär regression.

        Modellen använder en förklarande variabel för att
        förutsäga en målvariabel.

        Parameters
        ----------
        feature_column : str
            Variabeln som används för att göra förutsägelsen.

        target_column : str
            Variabeln som modellen ska förutsäga.

        test_size : float
            Andelen data som används som testdata.

        Returns
        -------
        dict
            Modellens koefficient, intercept, R² och MAE.
        """

        # Behåll bara de kolumner som modellen behöver.
        model_data = (
            self.data[
                [
                    feature_column,
                    target_column
                ]
            ]
            .dropna()
        )

        # X innehåller modellens förklarande variabel.
        #
        # Dubbla hakparenteser används eftersom scikit-learn
        # förväntar sig en tabell med rader och kolumner.
        x_values = model_data[[feature_column]]

        # y innehåller variabeln som ska förutsägas.
        y_values = model_data[target_column]

        # Dela upp datasetet i träningsdata och testdata.
        (
            x_train,
            x_test,
            y_train,
            y_test
        ) = train_test_split(
            x_values,
            y_values,
            test_size=test_size,
            random_state=self.random_state
        )

        # Träna den enkla regressionsmodellen.
        self.simple_model.fit(
            x_train,
            y_train
        )

        # Använd modellen för att förutsäga testvärden.
        predicted_values = self.simple_model.predict(
            x_test
        )

        # Beräkna R² för testdata.
        r_squared = self.simple_model.score(
            x_test,
            y_test
        )

        # Beräkna genomsnittligt absolut fel.
        mean_absolute_error_value = mean_absolute_error(
            y_test,
            predicted_values
        )

        # Hämta modellens koefficient och intercept.
        coefficient = self.simple_model.coef_[0]
        intercept = self.simple_model.intercept_

        # Den befintliga regressionsgrafen använder self.model.
        self.model = self.simple_model

        return {
            "feature_column": feature_column,
            "target_column": target_column,
            "test_size": test_size,
            "random_state": self.random_state,
            "number_train": len(x_train),
            "number_test": len(x_test),
            "coefficient": coefficient,
            "intercept": intercept,
            "r_squared": r_squared,
            "mean_absolute_error": mean_absolute_error_value
        }

    def multiple_regression(
        self,
        feature_columns: list[str],
        target_column: str = "systolic_bp",
        test_size: float = 0.20
    ) -> dict:
        """
        Genomför en multipel linjär regression.

        Modellen använder flera förklarande variabler för att
        förutsäga en målvariabel.

        Parameters
        ----------
        feature_columns : list[str]
            Variablerna som används för att göra förutsägelsen.

        target_column : str
            Variabeln som modellen ska förutsäga.

        test_size : float
            Andelen data som används som testdata.

        Returns
        -------
        dict
            Modellens koefficienter, intercept, R² och MAE.
        """

        # Skapa en lista med alla kolumner som behövs.
        required_columns = (
            feature_columns
            + [target_column]
        )

        # Ta bort rader med saknade värden i modellens kolumner.
        model_data = (
            self.data[required_columns]
            .dropna()
        )

        # X innehåller flera förklarande variabler.
        x_values = model_data[feature_columns]

        # y innehåller variabeln som ska förutsägas.
        y_values = model_data[target_column]

        # Dela upp data i träningsdata och testdata.
        (
            x_train,
            x_test,
            y_train,
            y_test
        ) = train_test_split(
            x_values,
            y_values,
            test_size=test_size,
            random_state=self.random_state
        )

        # Träna den multipla regressionsmodellen.
        self.multiple_model.fit(
            x_train,
            y_train
        )

        # Gör förutsägelser för testdata.
        predicted_values = self.multiple_model.predict(
            x_test
        )

        # Beräkna R² för testdata.
        r_squared = self.multiple_model.score(
            x_test,
            y_test
        )

        # Beräkna genomsnittligt absolut fel.
        mean_absolute_error_value = mean_absolute_error(
            y_test,
            predicted_values
        )

        # Koppla varje variabel till sin beräknade koefficient.
        coefficients = dict(
            zip(
                feature_columns,
                self.multiple_model.coef_
            )
        )

        return {
            "feature_columns": feature_columns,
            "target_column": target_column,
            "test_size": test_size,
            "random_state": self.random_state,
            "number_train": len(x_train),
            "number_test": len(x_test),
            "coefficients": coefficients,
            "intercept": self.multiple_model.intercept_,
            "r_squared": r_squared,
            "mean_absolute_error": mean_absolute_error_value
        }