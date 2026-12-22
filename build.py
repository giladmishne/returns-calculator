import csv, json, sys, xlrd
xls, cpi_csv, template, out = sys.argv[1:]
wb = xlrd.open_workbook(xls)
returns = wb.sheet_by_name('Returns by year')
header = next(r for r in range(returns.nrows) if returns.cell_value(r, 0) == 'Year')
names = [str(v) for v in returns.row_values(header)]
columns = {'stocks': 'S&P 500 (includes dividends)', 'cash': '3-month T.Bill', 'bonds': 'US T. Bond (10-year)',
           'corp': ' Baa Corporate Bond', 'homes': 'Real Estate', 'gold': 'Gold*'}
december = {int(r['observation_date'][:4]): float(r['CPIAUCNS']) for r in csv.DictReader(open(cpi_csv))
            if r['observation_date'][5:7] == '12' and r['CPIAUCNS']}
data = []
for r in range(header + 1, returns.nrows):
    year = returns.cell_value(r, 0)
    if not isinstance(year, float):
        break
    year = int(year)
    row = {'year': year}
    for key, name in columns.items():
        value = returns.cell_value(r, names.index(name))
        assert isinstance(value, float), (year, key, value)
        row[key] = round(value, 6)
    row['cpi'] = round(december[year] / december[year - 1] - 1, 6)
    data.append(row)
assert [d['year'] for d in data] == list(range(data[0]['year'], data[-1]['year'] + 1))
html = open(template).read().replace('__DATA__', json.dumps(data, separators=(',', ':'))) \
    .replace('__FIRST__', str(data[0]['year'])).replace('__LAST__', str(data[-1]['year']))
open(out, 'w').write(html)
print(len(data), data[0]['year'], data[-1]['year'])
for a, b in [(1971, 2003), (1974, 2025), (1928, 2025)]:
    sel = [d for d in data if a <= d['year'] <= b]
    res = {}
    for key in [*columns, 'cpi']:
        g = 1
        for d in sel: g *= 1 + d[key]
        res[key] = (round(100 * g, 2), round(100 * (g ** (1 / len(sel)) - 1), 2))
    print(a, b, res)
