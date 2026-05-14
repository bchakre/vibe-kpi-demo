import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
from kpi_city import city_kpi

def test_city_kpi_happy_path():
    result = city_kpi("Mumbai")
    
    assert result is not None, "Expected result for Mumbai"
    assert result["city"] == "Mumbai", f"Expected city Mumbai, got {result['city']}"
    assert result["n_customers"] == 4, f"Expected 4 customers, got {result['n_customers']}"
    print("Happy path test passed!")

def test_city_kpi_injection_attempt():
    result = city_kpi("Mumbai' OR 1=1 --")
    
    assert result is None, f"Expected None for injection attempt, got {result}"
    print("Injection attempt test passed!")

if __name__ == '__main__':
    test_city_kpi_happy_path()
    test_city_kpi_injection_attempt()
