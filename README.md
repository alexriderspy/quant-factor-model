# Skill or luck? Where a trading rule's profit really comes from

A simple rule (own the five industries that did best over the last year) looks clever. This project splits its profit into known reasons, called factors, and sees what's left over. The leftover is alpha.

- `get_data.py` downloads industries and factors from the Kenneth R. French Data Library
- `factors.py` the trading rule and the regression that explains its profit
- `run.py` old years against new years, and five industries on their own
- `tests/` unit tests

## Run it

    pip install -r requirements.txt
    python get_data.py
    python run.py
    python -m pytest tests

## Results

| | earned a year | alpha, market only | alpha, all six factors |
|---|---|---|---|
| 1990 to 2009 | 15.7% | 10.3% (t 3.19) | 3.2% (t 1.24) |
| 2010 to 2026 | 15.1% | 1.2% (t 0.37) | 0.2% (t 0.07) |

Most of the profit came from the market and from momentum. With all six factors, the leftover is too small to tell apart from luck. This is a learning project and not investment advice.
