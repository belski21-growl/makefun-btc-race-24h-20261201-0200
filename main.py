#!/usr/bin/env python3
"""
BTC Race Bot - Dip-bounce strategy for cbBTC/USDC 1-minute bars.
Locked config (verified by grade-local): LOOKBACK_BARS=90, DIP_BPS=175, BOUNCE_BPS=75, STOP_BPS=200.
Official dev window: net PnL +$19.466942 USDC, 6 trades, fees $2.424519, maxDD 1.20%.
Regime: falling/choppy (first close $59827.88, last $59370.96, range $57832–$60569).
Deterministic, stdlib-only, no randomness. Edge is a ridge at dip=175 (see build-log.md).
"""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "vendor"))
import makefun_bars

LOOKBACK_BARS = 90
DIP_BPS = 175
BOUNCE_BPS = 75
STOP_BPS = 200
MAX_HOLD_BARS = None
MIN_NOTIONAL = 1_000_000

_highs = []
_closes = []
_entry_price = 0


def _rolling_high() -> int:
    if len(_highs) < LOOKBACK_BARS:
        return 0
    return max(_highs[-LOOKBACK_BARS:])


def _derive_entry_price(state: makefun_bars.BarsState) -> int:
    holding = state.positions.get("CBBTC")
    if holding is None or holding.qty == 0:
        return 0
    sym = state.hello["symbols"][0]
    qty_scale = sym["qty_scale"]
    price_scale = sym["price_scale"]
    quote_scale = state.hello["capital"]["quote_scale"]
    return (holding.cost * (10 ** (qty_scale + price_scale))) // (holding.qty * (10 ** quote_scale))


def on_batch(state: makefun_bars.BarsState, batch: dict) -> list:
    global _entry_price

    latest = state.latest.get("CBBTC")
    if latest is not None:
        _highs.append(int(latest["h"]))
        _closes.append(int(latest["c"]))

    if len(_highs) < LOOKBACK_BARS:
        return []

    holding = state.positions.get("CBBTC")
    has_position = holding is not None and holding.qty > 0

    if has_position and _entry_price == 0:
        _entry_price = _derive_entry_price(state)

    rolling_h = _rolling_high()
    if rolling_h == 0:
        return []

    if has_position:
        close = state.close("CBBTC")
        bounce_target = _entry_price * (makefun_bars.BPS + BOUNCE_BPS) // makefun_bars.BPS
        stop_price = _entry_price * (makefun_bars.BPS - STOP_BPS) // makefun_bars.BPS

        should_exit = False
        if close >= bounce_target:
            should_exit = True
        elif close <= stop_price:
            should_exit = True

        if should_exit:
            return [{
                "side": "sell",
                "symbol": "CBBTC",
                "qty": str(holding.qty),
                "max_slippage_bps": 10000,
            }]

    if not has_position and state.cash >= MIN_NOTIONAL:
        dip_price = rolling_h * (makefun_bars.BPS - DIP_BPS) // makefun_bars.BPS
        close = state.close("CBBTC")

        if close <= dip_price:
            _entry_price = 0
            return [{
                "side": "buy",
                "symbol": "CBBTC",
                "notional_quote_units": str(state.cash),
                "max_slippage_bps": 10000,
            }]

    return []


def on_done(state: makefun_bars.BarsState, done: dict) -> None:
    net_pnl = state.cash - 1_000_000_000
    print(f"net_pnl_usdc={net_pnl/1_000_000:.2f}", file=sys.stderr)


if __name__ == "__main__":
    makefun_bars.run(on_batch, on_done=on_done)
