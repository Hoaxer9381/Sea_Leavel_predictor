import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data
    df = pd.read_csv("epa-sea-level.csv")

    # Create scatter plot
    fig, ax = plt.subplots()
    ax.scatter(df["Year"], df["CSIRO Adjusted Sea Level"])

    # First line of best fit (1880 onward)
    res = linregress(df["Year"], df["CSIRO Adjusted Sea Level"])

    years_extended = pd.Series(range(1880, 2051))
    ax.plot(years_extended,
            res.intercept + res.slope * years_extended,
            'r',
            label="Best Fit: All Data")

    # Second line of best fit (2000 onward)
    df_recent = df[df["Year"] >= 2000]
    res_recent = linregress(df_recent["Year"],
                            df_recent["CSIRO Adjusted Sea Level"])

    years_recent_extended = pd.Series(range(2000, 2051))
    ax.plot(years_recent_extended,
            res_recent.intercept + res_recent.slope * years_recent_extended,
            'green',
            label="Best Fit: 2000 onward")

    # Labels
    ax.set_xlabel("Year")
    ax.set_ylabel("Sea Level (inches)")
    ax.set_title("Rise in Sea Level")

    ax.legend()

    fig.savefig("sea_level_plot.png")
    return fig