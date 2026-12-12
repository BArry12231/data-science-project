# Assignment 01 · House sales in King County

CISC7204 Assignment 01, Module 06 final project. This portfolio version documents the submitted housing question and adds a reproducible held-out comparison.

## Question and dataset

How well do living area and other housing features explain sale prices in King County, Washington? The [IBM Skills Network course CSV](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DA0101EN-SkillsNetwork/labs/FinalModule_Coursera/data/kc_house_data_NaN.csv) contains 21,613 sales from May 2014 to May 2015. The course notebook credits the [King County house-sales dataset](https://www.kaggle.com/datasets/harlfoxem/housesalesprediction). The script reads from the course provider or accepts a local copy. The course notebook template and raw records are excluded from this repository.

## Method and results

The script compares a living-area-only linear regression against an 11-feature linear regression. It uses an 85/15 split and fits mean imputation using the training partition. The portfolio version uses held-out scores. The notebook submitted to Moodle uses in-sample scores for its earlier regression exercises.

![Scatter plot showing the positive association between living area and sale price.](figures/living-area-and-price.png)

![Log-scale box plots showing a higher median sale price among the 163 waterfront sales than among the 21,450 non-waterfront sales.](figures/waterfront-prices.png)

Living area and sale price have a Pearson correlation of 0.702. The held-out R² increases from 0.491 for living area alone to 0.6479 with eleven features. Median prices were USD 450,000 without waterfront and USD 1,400,000 with waterfront. See [computed results](results.json) for the recorded metrics.

## Limitations

The sales come from one county and an earlier market. A random split mixes sales across the time period. The price difference by waterfront status is descriptive and may also reflect location, house size, or other characteristics.

## Run

Save the IBM Skills Network course CSV linked above as `housing.csv`, then run:

```sh
python -m pip install -r requirements.txt
python analysis.py --data housing.csv
```

Running `python analysis.py` tries to fetch the CSV directly. Both commands regenerate the PNGs and `results.json`.
