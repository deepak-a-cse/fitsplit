# FitSplit

Generate a weekly gym training split in Python. Choose training days (3-6), goal (muscle / strength / fat loss) and level (beginner / intermediate / advanced). Includes a BMI calculator.

## Usage
```bash
python fitsplit.py --days 4 --goal muscle --level beginner
python fitsplit.py --days 6 --goal strength --level intermediate
python fitsplit.py --bmi 70 1.75
```

## How it works
- 3 days: full-body split; 4 days: upper/lower; 5 days: body-part split; 6 days: push/pull/legs twice.
- Each goal changes the set/rep scheme and rest times.
- Standard library only, no dependencies.

## Tests
```bash
python -m pytest test_fitsplit.py
```
