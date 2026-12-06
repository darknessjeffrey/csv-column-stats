# csv-column-stats

## The problem
You have numbers in a spreadsheet (CSV) and you want quick statistics for one column without opening a spreadsheet app.

## What it does
Reads a CSV file and reports count, minimum, maximum, mean, median, and standard deviation for one numeric column, addressed by name or by number.

## Requirements
- Python 3.8+
- Standard library only

## Usage
```bash
python3 csv-column-stats.py <file> <column-name-or-number>
```

## Examples
```bash
python3 csv-column-stats.py sales.csv price
python3 csv-column-stats.py sales.csv 2
```

## Example output
```
Column: price  (4 numeric values)
  count:    4
  min:      10.0
  max:      40.0
  mean:     25.0000
  median:   25.0
  stdev:    12.9099
```

## License
MIT
