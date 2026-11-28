"""
Modul för visualisering av hälsodata.
"""

import matplotlib.pyplot as plt
import pandas as pd


class HealthVisualizer:
    """
    Skapar olika diagram för hälsodatasetet.
    """

    def __init__(self, data: pd.DataFrame):
        """
        Spara datasetet som ska visualiseras.
        """
        self.data = data

    def plot_histogram(
        self,
        column: str,
        title: str,
        x_label: str,
        bins: int = 20
    ):
        """
        Skapa ett histogram för en numerisk variabel.
        """

        fig, ax = plt.subplots(figsize=(9, 6))

        ax.hist(
            self.data[column].dropna(),
            bins=bins,
            color="#4e79a7",
            edgecolor="white"
        )

        ax.set_title(title)
        ax.set_xlabel(x_label)
        ax.set_ylabel("Antal personer")
        ax.grid(axis="y", alpha=0.25)

        fig.tight_layout()

        return fig, ax

    def plot_boxplot(
        self,
        value_column: str,
        group_column: str,
        group_order: list,
        group_labels: list,
        title: str,
        y_label: str
    ):
        """
        Skapa ett boxplot-diagram för olika grupper.
        """

        group_values = []

        for group in group_order:
            values = self.data.loc[
                self.data[group_column] == group,
                value_column
            ].dropna()

            group_values.append(values)

        fig, ax = plt.subplots(figsize=(8, 6))

        boxplot = ax.boxplot(
            group_values,
            tick_labels=group_labels,
            patch_artist=True,
            showmeans=True
        )

        colors = [
            "#4e79a7",
            "#f28e2b",
            "#59a14f",
            "#e15759"
        ]

        for box, color in zip(
            boxplot["boxes"],
            colors
        ):
            box.set_facecolor(color)
            box.set_alpha(0.65)

        ax.set_title(title)
        ax.set_xlabel(group_column)
        ax.set_ylabel(y_label)
        ax.grid(axis="y", alpha=0.25)

        fig.tight_layout()

        return fig, ax

    def plot_bar_chart(
        self,
        column: str,
        category_order: list,
        category_labels: list,
        title: str,
        x_label: str
    ):
        """
        Skapa ett stapeldiagram med procent per kategori.
        """

        percentages = (
            self.data[column]
            .value_counts(normalize=True)
            .reindex(category_order)
            .mul(100)
        )

        fig, ax = plt.subplots(figsize=(8, 6))

        bars = ax.bar(
            category_labels,
            percentages,
            width=0.55,
            color=[
                "#4e79a7",
                "#f28e2b"
            ]
        )

        ax.bar_label(
            bars,
            fmt="%.1f %%"
        )

        ax.set_title(title)
        ax.set_xlabel(x_label)
        ax.set_ylabel("Andel personer (%)")
        ax.set_ylim(0, 100)
        ax.grid(axis="y", alpha=0.25)

        fig.tight_layout()

        return fig, ax

    def plot_standard_charts(self):
        """
        Kör de vanliga diagrammen tillsammans.

        Regression och Welch-test ingår inte här eftersom
        de behöver särskilda modell- och testresultat.
        """

        # Diagram 1: histogram över systoliskt blodtryck.
        self.plot_histogram(
            column="systolic_bp",
            title="Fördelning av systoliskt blodtryck",
            x_label="Systoliskt blodtryck (mmHg)",
            bins=20
        )

        # Diagram 2: boxplot över vikt efter kön.
        self.plot_boxplot(
            value_column="weight",
            group_column="sex",
            group_order=["F", "M"],
            group_labels=["Kvinnor", "Män"],
            title="Vikt efter kön",
            y_label="Vikt (kg)"
        )

        # Diagram 3: stapeldiagram över rökstatus.
        self.plot_bar_chart(
            column="smoker",
            category_order=["No", "Yes"],
            category_labels=[
                "Icke-rökare",
                "Rökare"
            ],
            title="Andel rökare och icke-rökare",
            x_label="Rökstatus"
        )

        # Visa alla tre diagrammen.
        plt.show()

    def plot_regression(
        self,
        model,
        feature_column: str,
        target_column: str
    ):
        """
        Skapa ett spridningsdiagram med regressionslinje.
        """

        plot_data = (
            self.data[
                [feature_column, target_column]
            ]
            .dropna()
            .sort_values(feature_column)
        )

        x_values = plot_data[[feature_column]]

        predicted_values = model.predict(x_values)

        fig, ax = plt.subplots(figsize=(9, 6))

        ax.scatter(
            plot_data[feature_column],
            plot_data[target_column],
            color="#4e79a7",
            alpha=0.45,
            label="Verkliga observationer"
        )

        ax.plot(
            plot_data[feature_column],
            predicted_values,
            color="#f28e2b",
            linewidth=3,
            label="Regressionslinje"
        )

        ax.set_title(
            "Samband mellan ålder och systoliskt blodtryck"
        )

        ax.set_xlabel("Ålder (år)")
        ax.set_ylabel(
            "Systoliskt blodtryck (mmHg)"
        )

        ax.legend()
        ax.grid(alpha=0.25)

        fig.tight_layout()

        return fig, ax

    def plot_welch_test(
        self,
        value_column: str,
        group_column: str,
        first_group,
        second_group,
        first_group_label: str,
        second_group_label: str,
        t_statistic: float,
        p_value: float,
        significance_level: float
    ):
        """
        Visualisera resultatet från Welch t-testet.

        Den vänstra grafen visar gruppernas fördelningar.
        Den högra grafen jämför p-värdet med signifikansnivån.
        """

        first_group_values = self.data.loc[
            self.data[group_column] == first_group,
            value_column
        ].dropna()

        second_group_values = self.data.loc[
            self.data[group_column] == second_group,
            value_column
        ].dropna()

        fig, axes = plt.subplots(
            nrows=1,
            ncols=2,
            figsize=(13, 6)
        )

        # Vänster graf: gruppernas blodtryck.
        boxplot = axes[0].boxplot(
            [
                first_group_values,
                second_group_values
            ],
            tick_labels=[
                first_group_label,
                second_group_label
            ],
            patch_artist=True,
            showmeans=True
        )

        colors = [
            "#f28e2b",
            "#4e79a7"
        ]

        for box, color in zip(
            boxplot["boxes"],
            colors
        ):
            box.set_facecolor(color)
            box.set_alpha(0.65)

        axes[0].set_title(
            "Blodtryck efter rökstatus"
        )

        axes[0].set_xlabel("Rökstatus")

        axes[0].set_ylabel(
            "Systoliskt blodtryck (mmHg)"
        )

        axes[0].grid(
            axis="y",
            alpha=0.25
        )

        # Höger graf: p-värdet jämförs med signifikansnivån.
        bars = axes[1].bar(
            [
                "P-värde",
                "Signifikansnivå"
            ],
            [
                p_value,
                significance_level
            ],
            color=[
                "#f28e2b",
                "#4e79a7"
            ],
            width=0.55
        )

        axes[1].bar_label(
            bars,
            labels=[
                f"{p_value:.3f}",
                f"{significance_level:.3f}"
            ],
            padding=3
        )

        axes[1].set_title(
            f"Welch t-test: t = {t_statistic:.3f}"
        )

        axes[1].set_ylabel("Värde")
        axes[1].grid(axis="y", alpha=0.25)

        if p_value < significance_level:
            decision_text = "Statistiskt signifikant"
            decision_color = "#2e7d32"
        else:
            decision_text = "Inte statistiskt signifikant"
            decision_color = "#c62828"

        axes[1].text(
            0.5,
            0.90,
            decision_text,
            transform=axes[1].transAxes,
            horizontalalignment="center",
            color=decision_color,
            fontweight="bold"
        )

        fig.suptitle(
            "Visualisering av ensidigt Welch t-test",
            fontsize=14,
            fontweight="bold"
        )

        fig.tight_layout()

        return fig, axes
    def plot_model_comparison(
        self,
        simple_result: dict,
        multiple_result: dict
    ):
        """
        Jämför enkel och multipel linjär regression med R² och MAE.
        """

        model_names = [
            "Enkel linjär regression",
            "Multipel linjär regression"
        ]

        r_squared_values = [
            simple_result["r_squared"],
            multiple_result["r_squared"]
        ]

        mae_values = [
            simple_result["mean_absolute_error"],
            multiple_result["mean_absolute_error"]
        ]

        fig, axes = plt.subplots(
            nrows=1,
            ncols=2,
            figsize=(12, 5)
        )

        # Diagram 1: R² – högre värde är bättre.
        r_squared_bars = axes[0].bar(
            model_names,
            r_squared_values,
            color=["#9ecae1", "#4292c6"]
        )

        axes[0].set_title("Jämförelse av R²")
        axes[0].set_ylabel("R²")
        axes[0].set_ylim(
            0,
            max(r_squared_values) + 0.15
        )
        axes[0].tick_params(
            axis="x",
            rotation=10
        )

        axes[0].bar_label(
            r_squared_bars,
            labels=[
                f"{value:.3f}"
                for value in r_squared_values
            ],
            padding=3
        )

        # Diagram 2: MAE – lägre värde är bättre.
        mae_bars = axes[1].bar(
            model_names,
            mae_values,
            color=["#fdbb84", "#e34a33"]
        )

        axes[1].set_title("Jämförelse av MAE")
        axes[1].set_ylabel("MAE (mmHg)")
        axes[1].set_ylim(
            0,
            max(mae_values) + 2
        )
        axes[1].tick_params(
            axis="x",
            rotation=10
        )

        axes[1].bar_label(
            mae_bars,
            labels=[
                f"{value:.2f}"
                for value in mae_values
            ],
            padding=3
        )

        fig.suptitle(
            "Jämförelse mellan regressionsmodeller",
            fontsize=14,
            fontweight="bold"
        )

        fig.tight_layout()

        return fig, axes