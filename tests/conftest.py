from src.calculator import *
import pytest

@pytest.fixture(scope="session")
def create_calc():
    return Calculator()
