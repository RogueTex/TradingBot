import pandas as pd
import numpy as np
from .base import BaseStrategy

class MomentumStrategy(BaseStrategy):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.prices = []

    def on_tick(self, row: pd.Series, position: int):
        mid = row['mid'] if 'mid' in row else (row['bid'] + row['ask'])/2
        self.prices.append(mid)
        if len(self.prices) < self.lookback + 1:
            return []
        past = self.prices[-self.lookback-1]
        ret = (mid - past) / past if past else 0.0
        orders = []
        if ret > self.threshold and position < self.max_position:
            orders.append({'side':'buy','type':'limit','price':row['ask'],'qty':1,'tag':f'mom r={ret:.4f}'})
        if ret < -self.threshold and position > -self.max_position:
            orders.append({'side':'sell','type':'limit','price':row['bid'],'qty':1,'tag':f'mom r={ret:.4f}'})
        return orders
