"""
Modul för statistiska analyser av hälsodatasetet
"""

import pandas as pd
from scipy import stats


class HealthAnalyzer:
    """
    Utför statistiska analyser av hälsodatasetet
    """

    def __init__(
        self,
        data: pd.DataFrame
    ):
        self.data = data

    def descriptive_statistics(
        self,
        columns: list[str]
    ) -> pd.DataFrame:
        """
        Beräkna beskrivande statistik för valda kolumner.

        
        """

        statistics_table = (
            self.data[columns]
            .agg([
                "mean",
                "median",
                "min",
                "max"
            ])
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
        Beräkna medelvärdet av en variabel för varje grupp.

        Parameters
        ----------
        value_column : str
            Den numeriska variabel som ska analyseras.

        group_column : str
            Variabeln som delar upp deltagarna i grupper.

        Returns
        -------
        pd.Series
            Medelvärdet för varje grupp.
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

        Returns t-värde, p-värde och statistiska beslut.
        """

        # Hämta värdena för den första gruppen.
        first_group_values = self.data.loc[
            self.data[group_column] == first_group,
            value_column
        ].dropna()

        # Hämta värdena för den andra gruppen.
        second_group_values = self.data.loc[
            self.data[group_column] == second_group,
            value_column
        ].dropna()

        # Genomför Welch t-test.
        #
        # equal_var=False betyder att modellen inte antar
        # att grupperna har samma varians.
        test_result = stats.ttest_ind(
            first_group_values,
            second_group_values,
            equal_var=False,
            alternative=alternative
        )

        # Kontrollera om p-värdet är mindre än signifikansnivån.
        is_significant = (
            test_result.pvalue
            < significance_level
        )

        if is_significant:
            decision = "Förkasta H₀"
        else:
            decision = "H₀ kan inte förkastas"

        return {
            "value_column": value_column,
            "group_column": group_column,
            "first_group": first_group,
            "second_group": second_group,
            "number_first_group": len(first_group_values),
            "number_second_group": len(second_group_values),
            "t_statistic": test_result.statistic,
            "p_value": test_result.pvalue,
            "significance_level": significance_level,
            "alternative": alternative,
            "is_significant": is_significant,
            "decision": decision
        }