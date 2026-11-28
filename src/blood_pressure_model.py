"""
Modul för regressionsanalys av systoliskt blodtryck.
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
        Sparar datasetet och skapar regressionsmodellen.

        data : pd.DataFrame
            Datasetet med hälsodata.

        random_state : int
            Seed för reproducerbar uppdelning av data.
        """
        self.data = data
        self.random_state = random_state
        self.model = LinearRegression()

    def simple_regression(
        self,
        feature_column: str = "age",
        target_column: str = "systolic_bp",
        test_size: float = 0.20
    ) -> dict:
        """
        Genomför en enkel linjär regression.

        Returnerar koefficient, intercept, R² och MAE.
        """

        # Skapa ett mindre dataset med kolumnerna
        # som används i regressionen.
        regression_data = (
            self.data[
                [feature_column, target_column]
            ]
            .dropna()
        )

        # X innehåller den förklarande variabeln.
        #
        # Dubbla hakparenteser används eftersom scikit-learn
        # förväntar sig en tvådimensionell matris.
        x_values = regression_data[[feature_column]]

        # y innehåller målvariabeln.
        y_values = regression_data[target_column]

        # Dela upp observationerna i träningsdata och testdata.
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

        # Träna regressionsmodellen på träningsdata.
        #
        # Här beräknar modellen bland annat koefficienten
        # och interceptet.
        self.model.fit(
            x_train,
            y_train
        )

        # Prediktera blodtryck för testobservationerna.
        predictions = self.model.predict(x_test)

        # R² visar hur stor del av variationen i testdata
        # som modellen kan förklara.
        r_squared = self.model.score(
            x_test,
            y_test
        )

        # MAE visar det genomsnittliga absoluta felet
        # mellan observerat och predikterat blodtryck.
        mean_error = mean_absolute_error(
            y_test,
            predictions
        )

        # Koefficienten beräknades när fit() kördes.
        coefficient = self.model.coef_[0]

        # Interceptet beräknades också när fit() kördes.
        intercept = self.model.intercept_

        # Skicka resultaten tillbaka till notebooken.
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
            "mean_absolute_error": mean_error
        }