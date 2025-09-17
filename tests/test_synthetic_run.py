import pandas as pd
from data_loader import make_synthetic_orderbook
from backtester import Backtester
from strategies.mean_reversion import MeanReversionStrategy
from metrics import compute_performance_metrics


def test_synthetic_run_executes():
    data = make_synthetic_orderbook(periods=300)
    strat = MeanReversionStrategy(lookback=30, threshold=0.5, max_position=10)
    bt = Backtester(data=data, strategy=strat, latency_ms=10, fee_per_share=0.0005, slippage_bps=1)
    results = bt.run()
    metrics = compute_performance_metrics(results)

    assert 'equity' in results and not results['equity'].empty
    assert 'final_equity' in metrics
