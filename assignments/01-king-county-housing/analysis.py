"""Reproduce the housing portfolio figures and fit a held-out baseline."""

import argparse
import json
from pathlib import Path
from urllib.error import URLError
from urllib.request import urlopen

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import EngFormatter
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline

BASE = Path(__file__).resolve().parent
SOURCE = (
    'https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/'
    'IBMDeveloperSkillsNetwork-DA0101EN-SkillsNetwork/labs/'
    'FinalModule_Coursera/data/kc_house_data_NaN.csv'
)
FEATURES = [
    'floors', 'waterfront', 'lat', 'bedrooms', 'sqft_basement', 'view',
    'bathrooms', 'sqft_living15', 'sqft_above', 'grade', 'sqft_living',
]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data', default=SOURCE, help='Optional local copy of the IBM course CSV.')
    args = parser.parse_args()
    if args.data == SOURCE:
        try:
            with urlopen(SOURCE, timeout=20) as response:
                data = pd.read_csv(response)
        except (URLError, TimeoutError) as error:
            parser.exit(1, f'IBM dataset download failed: {error}\n'
                        'Download the course CSV linked in the README and retry with --data PATH.\n')
    else:
        data = pd.read_csv(args.data)
    train, test = train_test_split(data, test_size=0.15, random_state=1)
    scores = {}
    for name, columns in [('living_area', ['sqft_living']), ('eleven_features', FEATURES)]:
        model = make_pipeline(SimpleImputer(strategy='mean'), LinearRegression())
        model.fit(train[columns], train['price'])
        scores[name] = round(model.score(test[columns], test['price']), 4)

    output = BASE / 'figures'
    output.mkdir(exist_ok=True)
    plt.rcParams.update({'font.size': 11, 'axes.spines.top': False, 'axes.spines.right': False})
    figure, ax = plt.subplots(figsize=(8, 4.8), layout='constrained')
    ax.scatter(data['sqft_living'], data['price'], s=6, alpha=0.22, color='#187271')
    ax.set(title='Larger homes generally sold for more', xlabel='Living area (square feet)', ylabel='Sale price (USD)')
    ax.yaxis.set_major_formatter(EngFormatter())
    figure.savefig(output / 'living-area-and-price.png', dpi=150)
    plt.close(figure)

    waterfront = [data.loc[data['waterfront'] == category, 'price'] for category in (0, 1)]
    labels = [f'{name} (n={len(values):,})' for name, values in zip(('No waterfront', 'Waterfront'), waterfront)]
    figure, ax = plt.subplots(figsize=(8, 4.8), layout='constrained')
    boxes = ax.boxplot(waterfront, tick_labels=labels, patch_artist=True,
                       flierprops={'markersize': 2, 'alpha': 0.25})
    for box, color in zip(boxes['boxes'], ('#a1cfcb', '#51a19b')):
        box.set_facecolor(color)
    ax.set_yscale('log')
    ax.set(title='Waterfront sales have a higher median price', ylabel='Sale price (USD, log scale)')
    ax.yaxis.set_major_formatter(EngFormatter())
    figure.savefig(output / 'waterfront-prices.png', dpi=150)
    plt.close(figure)

    results = {
        'rows': len(data),
        'test_rows': len(test),
        'correlation_living_area_price': round(data['sqft_living'].corr(data['price']), 4),
        'held_out_r_squared': scores,
        'waterfront_median_usd': {name: float(values.median()) for name, values in zip(('no', 'yes'), waterfront)},
    }
    (BASE / 'results.json').write_text(json.dumps(results, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(results, indent=2))


if __name__ == '__main__':
    main()
