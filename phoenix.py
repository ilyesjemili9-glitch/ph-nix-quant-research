"""Minimal sequential trade simulator; no live execution."""
from dataclasses import dataclass
import math

@dataclass(frozen=True)
class Trade:
    entry: float
    exit: float
    direction: int = 1

def simulate(trades, capital=10000.0, allocation=0.1, cost_bps=20.0):
    """Apply fixed equity fraction and round-trip costs to sequential trades."""
    if not all(map(math.isfinite, (capital, allocation, cost_bps))):
        raise ValueError("Non-finite configuration")
    if capital <= 0 or not 0 < allocation <= 1 or cost_bps < 0:
        raise ValueError("Invalid configuration")
    equity = [float(capital)]
    for trade in trades:
        if (not all(map(math.isfinite, (trade.entry, trade.exit)))
                or min(trade.entry, trade.exit) <= 0
                or trade.direction not in (-1, 1)):
            raise ValueError("Invalid trade")
        net = trade.direction * (trade.exit / trade.entry - 1) - cost_bps / 10000
        equity.append(max(0.0, equity[-1] * (1 + allocation * net)))
    peak = equity[0]
    drawdown = 0.0
    for value in equity:
        peak = max(peak, value)
        drawdown = max(drawdown, 1 - value / peak)
    return {"equity": equity, "max_drawdown": drawdown,
            "total_return": equity[-1] / capital - 1}
