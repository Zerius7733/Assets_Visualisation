# Compound Interest Assets Visualisation

Small Python project to simulate long-term portfolio growth from fixed monthly contributions and visualize results with charts.

## File
- `assets visualising.py`: runs the investment simulation, prints summary metrics, and displays two plots.

## What It Does
- Simulates monthly compounding using a fixed annual return.
- Adds a fixed monthly contribution each month.
- Tracks:
  - portfolio value over time
  - total capital contributed
  - gains (portfolio value minus total contributed)
- Prints end-of-period summary:
  - years invested
  - monthly contribution
  - annual return
  - total invested
  - final portfolio value
  - total gains

## Requirements
- Python 3.10+
- `matplotlib`

Install dependency:

```powershell
pip install matplotlib
```

## Run
From `Assets_Visualisation`:

```powershell
python ".\assets visualising.py"
```

## Customize Inputs
Edit these values in `assets visualising.py` inside `main()`:
- `monthly_contribution`
- `annual_return`
- `years`
- `initial_investment`

## Notes
- This is a deterministic projection, not a market-random simulation.
- Results depend entirely on your chosen input assumptions.
- Intended for planning/education, not financial advice.
