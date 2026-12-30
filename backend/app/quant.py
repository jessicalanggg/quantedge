import math
from statistics import stdev, mean, correlation

def metrics(prices):
    if len(prices)<3 or any(not math.isfinite(p) or p<=0 for p in prices):
        raise ValueError('At least three finite positive prices required')
    returns=[math.log(b/a) for a,b in zip(prices,prices[1:])]
    sd=stdev(prices)
    return {'log_returns':returns,'annualized_volatility':stdev(returns)*math.sqrt(252),'latest_zscore':(prices[-1]-mean(prices))/sd if sd else None}

def return_correlation(a,b):
    return correlation(metrics(a)['log_returns'],metrics(b)['log_returns'])
