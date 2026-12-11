import pytest

from analytics import (
    align_series,
    calculate_base_100,
    calculate_daily_returns,
    calculate_period_return,
)


def test_align_series_keeps_common_dates():
    instrument = [{"date": "2026-01-01"}, {"date": "2026-01-02"}]
    benchmark = [{"date": "2026-01-02"}, {"date": "2026-01-03"}]
    result = align_series(instrument, benchmark)
    assert result == ([{"date": "2026-01-02"}], [{"date": "2026-01-02"}])


def test_calculate_period_return_known_value():
    prices = [{"close": 100.0}, {"close": 110.0}]
    assert calculate_period_return(prices) == pytest.approx(10.0)


def test_calculate_base_100_single_row():
    prices = [{"date": "2026-01-01", "ticker": "AAPL", "close": 250.0}]
    result = calculate_base_100(prices)
    assert result == [{"date": "2026-01-01", "ticker": "AAPL", "value": 100.0}]


def test_calculate_daily_returns_known_values():
    prices = [{"close": 100.0}, {"close": 110.0}, {"close": 99.0}]
    assert calculate_daily_returns(prices, as_percent=True) == pytest.approx([10.0, -10.0])


def test_calculate_period_return_empty_list():
    with pytest.raises(ValueError):
        calculate_period_return([])
