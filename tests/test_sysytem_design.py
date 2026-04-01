import pytest
from system_design.q24_url_shortener import URLShortener
from system_design.q25_log_analytics import LogAnalytics

def test_url_shortener():
    short = URLShortener()
    url = short.shorten("https://example.com")
    assert short.restore(url) == "https://example.com"

def test_log_analytics():
    logs = LogAnalytics()
    logs.add_log("test")
    assert logs.total_logs() == 1