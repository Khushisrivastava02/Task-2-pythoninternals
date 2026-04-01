import pytest
from concurrency.q21_threading_vs_asyncio import asyncio_example
from concurrency.q22_asyncio_example import async_vs_thread
from concurrency.q23_profiling import profiling_example

# Test asyncio example (q21)
def test_asyncio_example():
    result = asyncio_example()
    assert result == "Asyncio complete"

# Test asyncio vs threading example (q22)
def test_async_vs_thread():
    result = asyncio_example()
    assert result == "Async wins"

# Test profiling example (q23)
def test_profiling_example():
    result = profiling_example()
    assert result == "Profiling done"