"""
Modul för statistiska analyser av hälsodatasetet.
"""

import pandas as pd
from scipy import stats


class HealthAnalyzer:
    """
    Utför statistiska analyser av hälsodatasetet.
    """

    def __init__(self, data: pd.DataFrame):
        """
        Sparar datasetet som ska analyseras.

        data : pd.DataFrame
            Datasetet med hälsodata.
        """
        self.data = data

    def descriptive_statistics(
        self,
        columns: list[str]
    ) -> pd.DataFrame:
        """
        Beräknar medelvärde, median, minimum och maximum.

        Returnerar en tabell med de statistiska resultaten.
        """
        statistics_table = (
            self.data[columns]
            .agg(["mean", "median", "min", "max"])
            .T
            .round(2)
        )

        statistics_table.columns = [
            "Medelvärde",
            "Median",
            "Minimum",
            "Maximum"
        ]

        return statistics_table

    def mean_by_group(
        self,
        value_column: str,
        group_column: str
    ) -> pd.Series:
        """
        Beräknar medelvärdet för varje grupp.
        """
        group_means = (
            self.data
            .groupby(group_column)[value_column]
            .mean()
            .round(2)
        )

        return group_means

    def welch_t_test(
        self,
        value_column: str,
        group_column: str,
        first_group,
        second_group,
        significance_level: float = 0.05,
        alternative: str = "greater"
    ) -> dict:
        """
        Genomför ett Welch t-test mellan två oberoende grupper.

        Returnerar en dictionary med testets t-värde,
        p-värde och statistiska beslut.
        """

        # Hämta värden för den första gruppen.
        first_group_values = self.data.loc[
            self.data[group_column] == first_group,
            value_column
        ].dropna()

        # Hämta värden för den andra gruppen.
        second_group_values = self.data.loc[
            self.data[group_column] == second_group,
            value_column
        ].dropna()

        # Genomför Welch t-test.
        # equal_var=False betyder att lika varians inte antas.
        test_result = stats.ttest_ind(
            first_group_values,
            second_group_values,
            equal_var=False,
            alternative=alternative
        )

        # Resultatet är statistiskt signifikant när p-värdet
        # är lägre än den valda signifikansnivån.
        is_significant = (
            test_result.pvalue < significance_level
        )

        if is_significant:
            decision = "Förkasta H₀"
        else:
            decision = "H₀ kan inte förkastas"

        return {
            "t_statistic": test_result.statistic,
            "p_value": test_result.pvalue,
            "significance_level": significance_level,
            "alternative": alternative,
            "is_significant": is_significant,
            "decision": decision
        }