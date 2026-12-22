# Returns calculator

What an amount invested in US stocks, bonds, gold, cash or housing would be worth over a chosen range of years, compared with inflation.

Live page: https://giladmishne.github.io/returns-calculator/

## Data

- Asset returns and year-end gold prices: Aswath Damodaran, NYU Stern, [histretSP.xls](https://pages.stern.nyu.edu/~adamodar/pc/datasets/histretSP.xls)
- Inflation: CPI-U from the US Bureau of Labor Statistics, via [FRED series CPIAUCNS](https://fred.stlouisfed.org/series/CPIAUCNS)

For information only, not investment advice.

## Rebuilding with newer data

`index.html` is generated from `template.html`; edit the template, not the output.

```sh
pip install xlrd
curl -O https://pages.stern.nyu.edu/~adamodar/pc/datasets/histretSP.xls
curl -o cpi.csv 'https://fred.stlouisfed.org/graph/fredgraph.csv?id=CPIAUCNS'
python3 build.py histretSP.xls cpi.csv template.html index.html
```
