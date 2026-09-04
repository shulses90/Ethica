"""
🌿 Ethica Bot - Eco Router
Routing intelligent des modèles basé sur critères éthiques et économiques
"""

from typing import Optional
import structlog

from app.config import get_settings, MODEL_PRICING, ECO_MODEL_PRIORITY

logger = structlog.get_logger()
settings = get_settings()


class EcoRouter:
    """
    Router éco-intelligent pour la sélection des modèles IA.
    
    Principes :
    1. Mistral prioritaire (🇫🇷 souveraineté)
    2. Modèle le moins cher adapté à la complexité
    3. Respect des quotas utilisateur
    4. Fallback intelligent si modèle indisponible
    """

    # Mots-clés de complexité (pré-lowered pour performance)
    HIGH_COMPLEXITY_KEYWORDS = [
        "analyse", "explique en détail", "compare", "stratégie",
        "code", "programme", "algorithme", "philosophie",
        "rédige", "écris un article", "dissertation",
    ]

    # Mots-clés créatifs (pré-lowered pour performance)
    CREATIVE_KEYWORDS = ["histoire", "poème", "imagine", "crée", "invente"]
    
    def __init__(self):
        self.mode = settings.eco_mode
        self.user_usage: dict[str, dict] = {}  # Cache usage par user
        
    def get_priority_list(self) -> list[str]:
        """Retourne la liste des modèles par ordre de priorité éco"""
        return ECO_MODEL_PRIORITY
    
    def analyze_complexity(self, query: str) -> int:
        """
        Analyse la complexité d'une requête (1-10).
        
        Heuristiques :
        - Longueur du message
        - Présence de mots-clés techniques
        - Demandes de créativité/analyse
        """
        complexity = 3  # Base
        query_lower = query.lower()  # On lower une seule fois pour performance
        
        # Longueur
        query_len = len(query)
        if query_len > 500:
            complexity += 2
        elif query_len > 200:
            complexity += 1
            
        # Mots-clés de complexité (Utilisation des constantes de classe)
        for keyword in self.HIGH_COMPLEXITY_KEYWORDS:
            if keyword in query_lower:
                complexity += 2
                break
                
        # Mots-clés créatifs (Utilisation des constantes de classe)
        for keyword in self.CREATIVE_KEYWORDS:
            if keyword in query_lower:
                complexity += 1
                break
        
        return min(complexity, 10)
    
    def select_model(
        self, 
        query: str, 
        preferred: Optional[str] = None,
        user_id: Optional[str] = None,
    ) -> str:
        """
        Sélectionne le modèle optimal selon le mode éco.
        
        Args:
            query: Message de l'utilisateur
            preferred: Modèle préféré (optionnel)
            user_id: ID utilisateur pour vérifier quotas
            
        Returns:
            Nom du modèle sélectionné
        """
        # Si modèle préféré valide et disponible
        if preferred and preferred in MODEL_PRICING:
            if self._check_quota(user_id, preferred):
                logger.info("Modèle préféré sélectionné", model=preferred)
                return preferred
            else:
                logger.warning("Quota dépassé pour modèle préféré", 
                             model=preferred, user_id=user_id)
        
        # Analyse de complexité
        complexity = self.analyze_complexity(query)
        
        # Sélection selon le mode
        if self.mode == "eco":
            return self._select_eco(complexity, user_id)
        elif self.mode == "performance":
            return self._select_performance(complexity, user_id)
        else:  # balanced
            return self._select_balanced(complexity, user_id)
    
    def _select_eco(self, complexity: int, user_id: Optional[str]) -> str:
        """Mode éco : toujours le moins cher qui peut gérer la complexité"""
        for model in ECO_MODEL_PRIORITY:
            if self._check_quota(user_id, model):
                # Gemini Flash et Mistral Small pour tout sauf haute complexité
                if complexity <= 7 and model in ["gemini-2.0-flash", "mistral-small-latest"]:
                    return model
                # Pour haute complexité, monter en gamme
                if complexity > 7 and model in ["mistral-medium-latest", "gpt-4o-mini"]:
                    return model
        
        # Fallback sur le premier disponible
        return ECO_MODEL_PRIORITY[0]
    
    def _select_balanced(self, complexity: int, user_id: Optional[str]) -> str:
        """Mode balanced : équilibre qualité/coût"""
        if complexity <= 3:
            # Simple : Mistral Small prioritaire (🇫🇷)
            preferred = ["mistral-small-latest", "gemini-2.0-flash", "gpt-4o-mini"]
        elif complexity <= 6:
            # Moyen : Mistral Medium ou GPT-4o-mini
            preferred = ["mistral-medium-latest", "gpt-4o-mini", "claude-3-5-haiku-latest"]
        else:
            # Complexe : modèles plus puissants
            preferred = ["mistral-large-latest", "gpt-4o", "claude-3-5-sonnet-latest"]
        
        for model in preferred:
            if self._check_quota(user_id, model):
                return model
        
        # Fallback
        return "mistral-small-latest"
    
    def _select_performance(self, complexity: int, user_id: Optional[str]) -> str:
        """Mode performance : meilleure qualité possible"""
        # Toujours utiliser les meilleurs modèles
        preferred = ["claude-3-5-sonnet-latest", "gpt-4o", "mistral-large-latest"]
        
        for model in preferred:
            if self._check_quota(user_id, model):
                return model
        
        # Fallback sur medium
        return "mistral-medium-latest"
    
    def _check_quota(self, user_id: Optional[str], model: str) -> bool:
        """Vérifie si l'utilisateur a encore du quota pour ce modèle"""
        if not user_id:
            return True
            
        # TODO: Implémenter vérification quota depuis DB
        # Pour l'instant, toujours True
        return True
    
    def estimate_cost(self, model: str, input_tokens: int, output_tokens: int) -> float:
        """Estime le coût d'une requête en euros"""
        if model not in MODEL_PRICING:
            return 0.0
            
        pricing = MODEL_PRICING[model]
        input_cost = (input_tokens / 1_000_000) * pricing["input"]
        output_cost = (output_tokens / 1_000_000) * pricing["output"]
        
        return round(input_cost + output_cost, 6)
    
    def log_usage(self, user_id: str, model: str, input_tokens: int, output_tokens: int):
        """Enregistre l'utilisation pour tracking"""
        cost = self.estimate_cost(model, input_tokens, output_tokens)
        
        if user_id not in self.user_usage:
            self.user_usage[user_id] = {"total_cost": 0, "total_tokens": 0, "requests": 0}
        
        self.user_usage[user_id]["total_cost"] += cost
        self.user_usage[user_id]["total_tokens"] += input_tokens + output_tokens
        self.user_usage[user_id]["requests"] += 1
        
        logger.info("Usage enregistré",
                   user_id=user_id,
                   model=model,
                   cost=cost,
                   tokens=input_tokens + output_tokens)
