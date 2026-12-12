"""Summarize the automobile teaching dataset and render two portfolio figures."""

import json
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd

BASE = Path(__file__).resolve().parent
SOURCE = (
    'https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/'
    'IBMDeveloperSkillsNetwork-DV0101EN-SkillsNetwork/Data%20Files/'
    'historical_automobile_sales.csv'
)


def load_data():
    local = BASE / 'historical_automobile_sales.csv'
    return pd.read_csv(local if local.exists() else SOURCE)


def main():
    data = load_data()
    averages = data.groupby('Recession')['Automobile_Sales'].mean()
    types = ['Supperminicar', 'Smallfamiliycar', 'Mediumfamilycar', 'Executivecar', 'Sports']
    type_names = dict(zip(types, ['Supermini', 'Small family', 'Medium family', 'Executive', 'Sports']))
    grouped = data.groupby(['Vehicle_Type', 'Recession'])['Automobile_Sales'].mean().unstack()
    grouped = grouped.rename(index=type_names).rename(columns={0: 'Outside recession', 1: 'Recession'})
    grouped = grouped.sort_values('Outside recession')
    output = BASE / 'figures'
    output.mkdir(exist_ok=True)
    plt.rcParams.update({'font.size': 11, 'axes.spines.top': False, 'axes.spines.right': False})
    figure, ax = plt.subplots(figsize=(8, 4.4), layout='constrained')
    yearly = data.groupby('Year')['Automobile_Sales'].mean()
    ax.plot(yearly.index, yearly, color='#187271', linewidth=2, marker='.', markersize=5)
    ax.set(title='Mean automobile sales by year', xlabel='Year', ylabel='Mean sales per monthly record (vehicles)')
    figure.savefig(output / 'sales-by-year.png', dpi=150)
    plt.close(figure)

    figure, ax = plt.subplots(figsize=(8, 4.6), layout='constrained')
    grouped.plot.barh(ax=ax, color=['#187271', '#d48b39'])
    ax.set(title='Automobile sales by vehicle type and recession status',
           ylabel='', xlabel='Mean sales per monthly record (vehicles)')
    ax.legend(frameon=False)
    figure.savefig(output / 'sales-by-type.png', dpi=150)
    plt.close(figure)

    results = {
        'records': len(data),
        'first_year': int(data['Year'].min()),
        'last_year': int(data['Year'].max()),
        'recession_records': int((data['Recession'] == 1).sum()),
        'mean_sales': {str(key): round(value, 2) for key, value in averages.items()},
        'by_type': grouped.round(2).to_dict(orient='index'),
    }
    (BASE / 'results.json').write_text(json.dumps(results, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(results, indent=2))


if __name__ == '__main__':
    main()
