# CISC7204 Data Science Projects

| Project | Material |
| --- | --- |
| Semester project · E-bike governance in Guangzhou | [Methods, aggregate data, analysis, and figures](semester-project/) |
| Assignment 01 · House sales in King County | [Housing analysis and figures](assignments/01-king-county-housing/) |
| Assignment 02 · Automobile sales during recessions | [Notebook, dashboard, and figures](assignments/02-automobile-sales/) |
| Practice 09 · Iris petal measurements | Reproduction and figures below |

## Practice 09 · Iris petal measurements

## Question

How clearly do petal length and petal width separate the three iris species in the UCI Iris dataset?

## Data

The dataset has 150 flowers, with 50 observations each for setosa, versicolor, and virginica. It records sepal and petal measurements in centimetres. The copy in `data/iris.csv` comes from the [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/53/iris); I added a header row and kept the original measurements. UCI lists the dataset under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), which permits reuse with attribution.

Citation: Fisher, R. A. (1936). *Iris* [Dataset]. UCI Machine Learning Repository. [https://doi.org/10.24432/C56C76](https://doi.org/10.24432/C56C76).

## Approach

`analysis.py` reads the CSV, calculates summary statistics for each species, and creates two figures with Pillow. The scatter plot shows every flower by petal length and width. The box plot compares petal length distributions; its boxes use inclusive quartiles. This is descriptive analysis, with no fitted classifier.

## Findings

![Scatter plot of petal length and width by species](visualizations/petal_scatter.png)

Setosa forms a distinct cluster in the two petal measurements. Its petal lengths run from 1.0 to 1.9 cm, while the other species start at 3.0 cm. Versicolor and virginica are less clear cut: their petal lengths overlap from 4.5 to 5.1 cm, and some points also sit close together when width is considered.

![Box plot of petal length by species](visualizations/petal_length_boxplot.png)

The median petal lengths are 1.50 cm for setosa, 4.35 cm for versicolor, and 5.55 cm for virginica. The visual gap between setosa and the other two species is much larger than the gap between versicolor and virginica.

## Limitation

This is a small historical dataset of 150 flowers. The plots describe these observations; they do not show how reliably the same pattern would hold for new samples from other locations or years.

## Reproduce the analysis

1. Use Python 3.10 or later.
2. Run `python -m pip install -r requirements.txt`.
3. Run `python analysis.py` from this repository's root folder.

The script reads `data/iris.csv` and regenerates `results.json` and both PNG files in `visualizations/`. No API key or external download is needed.
