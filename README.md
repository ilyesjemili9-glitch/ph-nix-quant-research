# PHOENIX Quant Research

Experimental Python toolkit inspired by the author's private PHOENIX research project. This initial prototype is not the complete private system.

## Features
- Sequential long/short trade simulation with round-trip costs
- Equity and drawdown calculation
- Synthetic example and unit tests

## Usage
Python 3.10+; no dependencies.

```sh
python example.py
python -m unittest discover -s tests
```

## Limitations
Trades must be supplied in chronological, non-overlapping order. No live execution, market data, portfolio allocation or proprietary signals are included. Results are hypothetical, not evidence of profitability. Adoption has not been established.

Contributions and reproducibility feedback are welcome.
