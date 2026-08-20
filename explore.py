"""
explore.py
Exploratory analysis of the Berkeley Earth Global Temperatures dataset.
Loads GlobalTemperatures.csv, cleans it, and surfaces a few key patterns:
- Long-term warming trend by decade
- Hottest and coldest years on record
- Rate of warming in the most recent decades vs. earlier ones
"""

import pandas as pd
import matplotlib.pyplot as plt

INPUT_FILE = "GlobalTemperatures.csv"

def load_and_clean():
    df = pd.read_csv(INPUT_FILE, parse_dates=["dt"])

    # Keep only the columns we need, drop rows with missing land temperature
    df = df[["dt", "LandAverageTemperature"]].dropna()
    df["year"] = df["dt"].dt.year

    return df


def yearly_averages(df):
    yearly = df.groupby("year")["LandAverageTemperature"].mean().reset_index()
    return yearly


def decade_averages(yearly):
    yearly["decade"] = (yearly["year"] // 10) * 10
    decade_avg = yearly.groupby("decade")["LandAverageTemperature"].mean().reset_index()
    return decade_avg


def main():
    print("Loading and cleaning data...")
    df = load_and_clean()

    yearly = yearly_averages(df)
    decade_avg = decade_averages(yearly)

    # --- Pattern 1: Hottest and coldest years ---
    hottest = yearly.loc[yearly["LandAverageTemperature"].idxmax()]
    coldest = yearly.loc[yearly["LandAverageTemperature"].idxmin()]
    print(f"\nHottest year on record: {int(hottest['year'])} "
          f"({hottest['LandAverageTemperature']:.2f}°C average)")
    print(f"Coldest year on record: {int(coldest['year'])} "
          f"({coldest['LandAverageTemperature']:.2f}°C average)")

    # --- Pattern 2: Warming trend by decade ---
    print("\nAverage temperature by decade:")
    print(decade_avg.to_string(index=False))

    # --- Pattern 3: Recent vs early warming rate ---
    early = yearly[yearly["year"] < 1900]["LandAverageTemperature"].mean()
    recent = yearly[yearly["year"] >= 1990]["LandAverageTemperature"].mean()
    print(f"\nAverage temp before 1900: {early:.2f}°C")
    print(f"Average temp from 1990 onward: {recent:.2f}°C")
    print(f"Difference: {recent - early:.2f}°C warmer in the recent period")

    # --- Plot the yearly trend ---
    plt.figure(figsize=(12, 6))
    plt.plot(yearly["year"], yearly["LandAverageTemperature"], alpha=0.4, label="Yearly average")
    plt.plot(decade_avg["decade"], decade_avg["LandAverageTemperature"],
              marker="o", color="#c0392b", label="Decade average")
    plt.title("Global Land Average Temperature (1750-2015)")
    plt.xlabel("Year")
    plt.ylabel("Temperature (°C)")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig("global_temperature_trend.png", dpi=150)
    print("\nChart saved as global_temperature_trend.png")
    plt.show()


if __name__ == "__main__":
    main()
