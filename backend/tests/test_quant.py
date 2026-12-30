import math
import pytest
from app.quant import metrics, return_correlation

def test_returns():
    assert metrics([100,110,121])['log_returns']==pytest.approx([math.log(1.1)]*2)
def test_constant():
    assert metrics([5,5,5])['annualized_volatility']==0
    assert metrics([5,5,5])['latest_zscore'] is None
@pytest.mark.parametrize('p',[[1,2],[1,0,2],[1,float('nan'),2]])
def test_invalid(p):
    with pytest.raises(ValueError): metrics(p)
def test_correlation():
    assert return_correlation([1,2,3],[2,4,6])==pytest.approx(1)
