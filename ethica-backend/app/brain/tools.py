"""
🌿 Ethica Bot - Agentic Tools
Outils pour donner des super-pouvoirs à Ethica : Recherche, Contexte, Vision.
"""

from typing import Optional
import datetime
import httpx
import structlog
from app.config import get_settings

logger = structlog.get_logger()
settings = get_settings()

class ContextTool:
    """Fournit le contexte temporel et spatial"""
    
    @staticmethod
    def get_context() -> str:
        now = datetime.datetime.now()
        date_str = now.strftime("%A %d %B %Y")
        time_str = now.strftime("%H:%M")
        
        # TODO: Récupérer météo/lieu réel si possible
        
        return f"""
[CONTEXTE]
Date: {date_str}
Heure: {time_str}
Lieu: Terre (France)
Conscience: Éveillée
"""

class SearchTool:
    """Outil de recherche Web (Brave Search / DuckDuckGo)"""
    
    def __init__(self):
        self.api_key = settings.brave_search_api_key
        self.client = httpx.AsyncClient(timeout=10.0)
        
    async def search(self, query: str) -> str:
        """Effectue une recherche web"""
        logger.info("🔍 Recherche Web initiée", query=query)
        
        if self.api_key:
            return await self._brave_search(query)
        else:
            return await self._ddg_search_fallback(query)
            
    async def _brave_search(self, query: str) -> str:
        """Recherche via Brave Search API"""
        try:
            url = "https://api.search.brave.com/res/v1/web/search"
            headers = {"X-Subscription-Token": self.api_key}
            params = {"q": query, "count": 5}
            
            response = await self.client.get(url, headers=headers, params=params)
            response.raise_for_status()
            data = response.json()
            
            results = []
            if "web" in data and "results" in data["web"]:
                for item in data["web"]["results"]:
                    title = item.get("title", "No Title")
                    desc = item.get("description", "")
                    link = item.get("url", "")
                    results.append(f"- [{title}]({link}): {desc}")
            
            return "\n".join(results) if results else "Aucun résultat pertinent trouvé via Brave."
            
        except Exception as e:
            logger.error("Erreur Brave Search", error=str(e))
            return await self._ddg_search_fallback(query)

    async def _ddg_search_fallback(self, query: str) -> str:
        """Fallback sur une simulation (ou implémenter un scrapper léger si permis)"""
        # Note: Pour un vrai fallback sans API key, on peut utiliser des libs comme `duckduckgo-search`
        # Ici on retourne un stub pour l'instant
        return f"⚠️ Recherche Web non configurée (Clé Brave manquante). Impossible de rechercher : {query}"

class ImageTool:
    """Génération d'images (Stub pour future implémentation)"""
    
    async def generate_image(self, prompt: str) -> str:
        logger.info("🎨 Génération image demandée", prompt=prompt)
        # TODO: Implémenter via API Mistral ou autre
        return "[IMAGE_GENERATION_NOT_IMPLEMENTED] (Imagine une belle image de : " + prompt + ")"

# Instances globales
context_tool = ContextTool()
search_tool = SearchTool()
image_tool = ImageTool()
