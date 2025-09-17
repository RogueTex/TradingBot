import pandas as pd
import numpy as np
from .base import BaseStrategy

class MeanReversionStrategy(BaseStrategy):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.prices = []

    def on_tick(self, row: pd.Series, position: int):
        mid = row['mid'] if 'mid' in row else (row['bid'] + row['ask'])/2
        self.prices.append(mid)
        if len(self.prices) < self.lookback:
            return []
        window = np.array(self.prices[-self.lookback:])
        mean = window.mean()
        std = window.std() if window.std() > 1e-9 else 1.0
        z = (mid - mean) / std
        orders = []
        # If price above mean by threshold -> sell
        if z > self.threshold and position > -self.max_position:
            orders.append({'side':'sell','type':'limit','price':row['bid'],'qty':1,'tag':f'mr z={z:.2f}'})
        # If price below mean by threshold -> buy
        if z < -self.threshold and position < self.max_position:
            orders.append({'side':'buy','type':'limit','price':row['ask'],'qty':1,'tag':f'mr z={z:.2f}'})
        return orders
