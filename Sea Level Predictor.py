import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress
import numpy as np

def draw_plot():
    # Read data
    df = pd.read_csv('epa-sea-level.csv')

    # Create scatter plot
    fig, ax = plt.subplots(figsize=(12,6))
    ax.scatter(df['Year'], df['CSIRO Adjusted Sea Level'], color='blue', s=10)

    # First line of best fit: all data
    slope_all, intercept_all, r_value, p_value, std_err = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    
    # Predict y-values from 1880 to 2050
    years_all = np.arange(df['Year'].min(), 2051)
    sea_level_all = intercept_all + slope_all * years_all
    ax.plot(years_all, sea_level_all, color='red', label='Fit: All Years')

    # Second line of best fit: from 2000 to most recent year
    df_recent = df[df['Year'] >= 2000]
    slope_recent, intercept_recent, r_value, p_value, std_err = linregress(df_recent['Year'], df_recent['CSIRO Adjusted Sea Level'])
    
    years_recent = np.arange(2000, 2051)
    sea_level_recent = intercept_recent + slope_recent * years_recent
    ax.plot(years_recent, sea_level_recent, color='green', label='Fit: 2000 onwards')

    # Add labels and title
    ax.set_xlabel('Year')
    ax.set_ylabel('Sea Level (inches)')
    ax.set_title('Rise in Sea Level')
    ax.legend()

    # Save figure
    fig.savefig('sea_level_plot.png')
    return fig
