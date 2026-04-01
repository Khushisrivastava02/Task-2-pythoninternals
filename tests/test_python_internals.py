import pytest
from python_internals.q1_memory import memory_example
from python_internals.q2_gil import gil_example
from python_internals.q3_new_init import new_vs_init_example, static_vs_class_example
from python_internals.q4_context import MyContextManager
from python_internals.q5_descriptors import PositiveInteger
from python_internals.q6_decorator import retry_decorator
from python_internals.q7_generators import number_generator

def test_memory_example():
    assert memory_example() == "Memory works"

def test_gil_example():
    assert gil_example() == "GIL explained"

def test_new_vs_init():
    obj = new_vs_init_example(5)
    assert new_vs_init_example(obj) is not None

def test_static_vs_class():
    assert static_vs_class_example() == "Static vs Class"

def test_context_manager():
    with MyContextManager() as val:
        assert val == "Entered"

def test_positive_integer_descriptor():
    class Dummy:
        value = PositiveInteger()
    d = Dummy()
    d.value = 10
    assert d.value == 10

def test_retry_decorator():
    counter = {"count": 0}
    @retry_decorator(retries=2)
    def fail_once():
        counter["count"] += 1
        if counter["count"] < 2:
            raise Exception("Fail")
        return True
    assert fail_once() is True

def test_number_generator():
    gen = number_generator(3)
    assert list(gen) == [0, 1, 2]