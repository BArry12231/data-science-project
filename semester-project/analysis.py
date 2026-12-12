"""Render two figures from aggregate labels in the Class A Team 02 archive."""

import csv
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

BASE = Path(__file__).resolve().parent
DIMENSIONS = [
    ('speaker', 'Who was speaking in the Guangzhou e-bike corpus?'),
    ('stance', 'How were comments about e-bike governance classified?'),
]
ROWS = 20_314


def main():
    with (BASE / 'aggregate-labels.csv').open(encoding='utf-8', newline='') as source:
        records = list(csv.DictReader(source))
    output = BASE / 'figures'
    output.mkdir(exist_ok=True)
    plt.rcParams.update({'font.size': 11, 'axes.spines.top': False, 'axes.spines.right': False})
    for dimension, title in DIMENSIONS:
        labels = [(row['label'], int(row['count'])) for row in records if row['dimension'] == dimension]
        labels.sort(key=lambda item: item[1])
        if sum(count for _, count in labels) != ROWS:
            raise ValueError(f'Unexpected total in {dimension}.')
        figure, ax = plt.subplots(figsize=(9, 5.2), layout='constrained')
        bars = ax.barh([label for label, _ in labels], [count / ROWS for _, count in labels], color='#187271')
        ax.bar_label(bars, labels=[f'{count:,} ({count / ROWS:.1%})' for _, count in labels], padding=5)
        ax.set(xlim=(0, 0.78), xlabel='Share of 20,314 coded comments', title=title)
        ax.xaxis.set_major_formatter(PercentFormatter(1))
        ax.grid(axis='x', alpha=0.2)
        ax.set_axisbelow(True)
        figure.savefig(output / f'{dimension}.png', dpi=150)
        plt.close(figure)


if __name__ == '__main__':
    main()
