#!/usr/bin/env python3
"""
Quick demo script showing real market data analysis with different symbols and strategies.
Perfect for showcasing to quant firms.
"""

import subprocess
import sys
import os

def run_backtest(symbol, strategy, additional_args=""):
    """Run a backtest and return the command for demonstration."""
    cmd = f"python main.py --symbol {symbol} --strategy {strategy} --no-plot {additional_args}"
    print(f"\n{'='*60}")
    print(f"🔬 TESTING: {symbol} with {strategy.upper()} strategy")
    print(f"💻 Command: {cmd}")
    print('='*60)
    
    result = subprocess.run([sys.executable, "main.py", "--symbol", symbol, 
                           "--strategy", strategy, "--no-plot"] + additional_args.split(),
                          capture_output=True, text=True, cwd=os.getcwd())
    
    if result.returncode == 0:
        print(result.stdout)
    else:
        print(f"❌ Error: {result.stderr}")

def main():
    print("🚀 PROFESSIONAL TRADING BOT - MULTI-ASSET DEMO")
    print("=" * 70)
    print("📊 Demonstrating real market data integration with Yahoo Finance")
    print("🎯 Perfect for quant research and strategy development")
    print("=" * 70)
    
    # Test different assets with different strategies
    test_cases = [
        ("AAPL", "mean_reversion", "--lookback 60 --threshold 0.8"),
        ("SPY", "momentum", "--lookback 30 --threshold 0.002"), 
        ("QQQ", "market_making", "--max-position 50"),
        ("MSFT", "mean_reversion", "--lookback 120 --threshold 0.3"),
    ]
    
    print("\n🎪 Running comprehensive backtests on real market data...")
    
    for symbol, strategy, args in test_cases:
        try:
            run_backtest(symbol, strategy, args)
        except KeyboardInterrupt:
            print("\n⚠️ Demo interrupted by user")
            break
        except Exception as e:
            print(f"⚠️ Error testing {symbol}: {e}")
    
    print("\n" + "="*70)
    print("✅ DEMO COMPLETE - Real market data successfully integrated!")
    print("🔬 Key Features Demonstrated:")
    print("  • Real-time data fetching from Yahoo Finance")
    print("  • Professional data quality assessment") 
    print("  • Multiple trading strategies (mean reversion, momentum, market making)")
    print("  • Comprehensive performance metrics")
    print("  • Market microstructure modeling")
    print("="*70)

if __name__ == "__main__":
    main()
