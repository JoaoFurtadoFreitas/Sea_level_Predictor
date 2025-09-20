import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress
import numpy as np   # faltava essa importação

def draw_plot():
    # Read data from file
    df = pd.read_csv("epa-sea-level.csv")

    # Create scatter plot
    plt.figure(figsize=(10, 6))
    plt.scatter(df["Year"], df["CSIRO Adjusted Sea Level"], alpha=0.7)

    # Create first line of best fit (1880 até 2050)
    slope, intercept, _, _, _ = linregress(df["Year"], df["CSIRO Adjusted Sea Level"])
    years_extended = np.arange(1880, 2051)
    plt.plot(years_extended, intercept + slope * years_extended, "r")

    # Create second line of best fit (2000 até 2050)
    df_recent = df[df["Year"] >= 2000]
    slope_recent, intercept_recent, _, _, _ = linregress(
        df_recent["Year"].to_numpy(), df_recent["CSIRO Adjusted Sea Level"].to_numpy()
    )
    years_recent = np.arange(2000, 2051)
    plt.plot(years_recent, intercept_recent + slope_recent * years_recent, "g")

    # Add labels and title
    plt.xlabel("Year")
    plt.ylabel("Sea Level (inches)")
    plt.title("Rise in Sea Level")

    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig("sea_level_plot.png")
    return plt.gca()
