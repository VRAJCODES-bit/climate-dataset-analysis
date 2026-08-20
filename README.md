# Global Climate Dataset Analysis

An exploratory data analysis of the [Berkeley Earth Global Temperatures
dataset](https://www.kaggle.com/datasets/berkeleyearth/climate-change-earth-surface-temperature-data),
looking at global land temperature trends from 1750 to 2015.

Built as a personal project alongside my B.Tech in Climate Change at
Anant National University, to practice working with a real, large-scale
climate dataset rather than a small API pull.

## About the dataset

Compiled by Berkeley Earth from 1.6 billion temperature reports across
16 archives, spanning over 39,000 weather stations worldwide. Full
credit to Berkeley Earth for the underlying data.

## What this analysis does

- Cleans and aggregates ~265 years of daily/monthly land temperature
  records into yearly and decade-level averages
- Identifies the hottest and coldest years on record
- Compares average temperatures before 1900 vs. from 1990 onward, to
  quantify the recent warming trend
- Visualizes the full trend with both yearly (noisy) and decade-level
  (smoothed) lines on one chart

## Sample findings

```
Hottest year on record: 2015 (9.83°C average)
Coldest year on record: 1826 (7.98°C average)

Average temp before 1900: 8.32°C
Average temp from 1990 onward: 9.36°C
Difference: 1.04°C warmer in the recent period
```

*(Exact numbers depend on the dataset version — see your own output
when you run it.)*

## Sample output

![Global Temperature Trend](global_temperature_trend.png)

## How to run it

1. Download `GlobalTemperatures.csv` from the
   [Kaggle dataset page](https://www.kaggle.com/datasets/berkeleyearth/climate-change-earth-surface-temperature-data)
   and place it in this folder (not included in this repo due to file size).

2. Clone this repository:
   ```
   git clone https://github.com/VRAJCODES-bit/climate-dataset-analysis.git
   cd climate-dataset-analysis
   ```

3. Install the required libraries:
   ```
   pip install pandas matplotlib
   ```

4. Run the analysis:
   ```
   python explore.py
   ```

## Tech used

- Python
- pandas (data cleaning & aggregation)
- matplotlib (visualization)

## Possible next steps

- Break the analysis down by country using `GlobalLandTemperaturesByCountry.csv`
- Compare warming rates across different regions
- Build an interactive version with Streamlit or Plotly
