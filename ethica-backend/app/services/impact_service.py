"""
🌿 Ethica Bot - Impact Service
Service de calcul de l'impact environnemental (CO2 et Eau)
"""

from dataclasses import dataclass
from typing import Dict

@dataclass
class ImpactMetrics:
    carbon_g: float  # Grammes de CO2
    water_ml: float  # Millilitres d'eau

class ImpactService:
    """
    Calcule l'impact environnemental basé sur l'utilisation des modèles.
    Sources approx: 
    - CO2: ~0.3g par requête (basé sur GPT-3/Mistral approx)
    - Eau: ~0.5ml par 10-50 tokens (refroidissement serveurs)
    """
    
    # Intensité par 1000 tokens
    # Ces valeurs sont des estimations pédagogiques pour la persona Ethica
    MODELS_INTENSITY = {
        "mistral-small-latest": {"carbon": 0.2, "water": 0.4},
        "mistral-medium-latest": {"carbon": 0.5, "water": 1.0},
        "mistral-large-latest": {"carbon": 0.8, "water": 2.0},
        "default": {"carbon": 0.4, "water": 0.8}
    }

    @classmethod
    def calculate_impact(cls, model_name: str, token_count: int) -> ImpactMetrics:
        """
        Calcule l'impact d'une génération.
        """
        intensity = cls.MODELS_INTENSITY.get(model_name, cls.MODELS_INTENSITY["default"])
        
        # Calcul (valeur pour 1000 tokens * rapport)
        factor = token_count / 1000.0
        
        carbon = intensity["carbon"] * factor
        water = intensity["water"] * factor
        
        return ImpactMetrics(
            carbon_g=round(carbon, 4),
            water_ml=round(water, 4)
        )

    @classmethod
    def get_session_summary(cls, total_tokens: int, model_name: str = "default") -> ImpactMetrics:
        """Retourne un résumé pour une session complète"""
        return cls.calculate_impact(model_name, total_tokens)
