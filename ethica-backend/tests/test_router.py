import pytest
from app.brain.router import EcoRouter
from app.config import get_settings

settings = get_settings()

@pytest.fixture
def router():
    return EcoRouter()

def test_router_initialization(router):
    assert router.mode == settings.eco_mode

def test_analyze_complexity_simple(router):
    query = "Bonjour, qui es-tu ?"
    complexity = router.analyze_complexity(query)
    # Simple query should be low complexity
    assert complexity <= 3

def test_analyze_complexity_complex(router):
    query = "Analyse en détail les impacts géopolitiques de l'IA générative et écris une dissertation sur le sujet."
    complexity = router.analyze_complexity(query)
    # Complex query should be high complexity
    assert complexity >= 5

def test_select_eco_mode(router):
    # Force eco mode
    router.mode = "eco"
    model = router.select_model("Bonjour")
    # Should pick one of the eco priority models
    assert model in ["google/gemini-2.0-flash-exp:free", "gemini-2.0-flash", "mistral-small-latest", "huggingfaceh4/zephyr-7b-beta:free", "mistralai/mistral-small-24b-instruct-2501"]

def test_select_preferred_model(router):
    model = router.select_model("Bonjour", preferred="gpt-4o")
    assert model == "gpt-4o"

def test_estimate_cost(router):
    # Test cost calculation for a known model
    cost = router.estimate_cost("gpt-4o", 1000, 1000)
    # Input: 5$/1M * 1000 = 0.005
    # Output: 15$/1M * 1000 = 0.015
    # Total: 0.02
    assert cost == pytest.approx(0.02)
