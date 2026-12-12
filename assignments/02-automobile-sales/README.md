# Assignment 02 · Automobile sales during recessions

CISC7204 Assignment 02, Module 05 final project. This portfolio version includes the submitted exploratory notebook and Dash dashboard, with a shared data loader and two static figures.

## Question and dataset

How do recorded monthly automobile sales differ between recession and non-recession periods, overall and across vehicle types? The [IBM Skills Network teaching CSV](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DV0101EN-SkillsNetwork/Data%20Files/historical_automobile_sales.csv) spans 1980–2023 and has 528 monthly records, 113 flagged as recession months. The code reads from IBM's source by default. The raw CSV is excluded from this repository.

## Method and results

The notebook explores sales, indicators, and advertising by year and recession status. The charts below show yearly mean sales and the mean sale volume per observed monthly record in each vehicle category, grouped by recession status. Mean sales were 648.52 during recessions and 2,816.75 outside recessions. In the sports category, the corresponding means were 170.33 and 2,910.64. The [results file](results.json) contains all categories.

![Line chart of mean sales by year from 1980 to 2023.](figures/sales-by-year.png)

![Grouped bars comparing category-level mean sales during and outside recession months. Sports cars show the largest absolute drop.](figures/sales-by-type.png)

## Limitations

These comparisons are descriptive. Vehicle types are not equally represented in the observed periods, and year, market conditions, and category mix can affect the averages. Treat the CSV as a teaching dataset.

## Run

```sh
python -m pip install -r requirements.txt
python make_figures.py
python recession_dashboard.py
```

The dashboard has recession and yearly reports at [localhost:8050](http://127.0.0.1:8050/). For the notebook, start `python -m jupyter lab` and run `analysis.ipynb` in a Python kernel from that environment. For offline use, place the provider CSV next to the scripts as `historical_automobile_sales.csv`.
