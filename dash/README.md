# Climate Dashboard — Interactive visualization of historical climate data

## Description
Interactive dashboard for exploring historical climate data (temperature and precipitation) from Valencia, Madrid, and Barcelona spanning 1980 to 2019. Features reactive charts, year-range filtering, and per-year precipitation breakdowns across three city tabs.

## Problem
Static climate series make it difficult to compare trends across cities and time periods. Analysts and researchers need a responsive tool to filter by variable, date range, and location without switching between separate visualizations.

## Approach
A Dash web application with a tabbed interface (one per city). Each tab provides a multi-select dropdown for temperature series (TAVG, TMAX, TMIN), a range slider for filtering by year, and a precipitation section that displays yearly averages, totals, and monthly bar charts on demand. All visualizations use Plotly for interactive, browser-based exploration.

## Results
Fully functional dashboard with six reactive callbacks (two per city: temperature graph + precipitation stats/bar chart). Missing values are interpolated linearly. The interface is clean, single-file, and runs without a build step.

## Stack
Python, Dash, Plotly, Pandas

## How to run
```bash
pip install -r requirements.txt && python app.py
```

## Future improvements
- Add more cities from the NOAA dataset
- Export filtered data to CSV
- Incorporate climate predictions or anomaly detection

## Data
Public data from NOAA (National Centers for Environmental Information), downloaded from https://www.ncdc.noaa.gov/cdo-web/search.

## Disclaimer
Este proyecto fue desarrollado como practica universitaria en el Grado de Ciencia de Datos (UV).
