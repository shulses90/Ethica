"""
🌿 Ethica Bot - AI Providers
Multi-provider IA avec Mistral prioritaire (🇫🇷)
"""

from abc import ABC, abstractmethod
from typing import AsyncGenerator, Optional
import structlog
import httpx

from app.config import get_settings

logger = structlog.get_logger()
settings = get_settings()


class BaseProvider(ABC):
    """Interface commune pour tous les providers IA"""
    
    @abstractmethod
    async def generate(
        self, 
        messages: list[dict],
        model: str,
        stream: bool = True,
    ) -> AsyncGenerator[str, None]:
        """Génère une réponse en streaming"""
        pass
    
    @abstractmethod
    async def count_tokens(self, text: str) -> int:
        """Compte les tokens d'un texte"""
        pass


class MistralProvider(BaseProvider):
    """
    🇫🇷 Provider Mistral AI (PRIORITAIRE)
    Souveraineté française, excellent rapport qualité/prix
    """
    
    def __init__(self):
        self.api_key = settings.mistral_api_key
        self.base_url = "https://api.mistral.ai/v1"
        self.client = httpx.AsyncClient(timeout=60.0)
        
    async def generate(
        self,
        messages: list[dict],
        model: str = "mistral-small-latest",
        stream: bool = True,
    ) -> AsyncGenerator[str, None]:
        """Génère une réponse avec Mistral"""
        if not self.api_key:
            raise ValueError("MISTRAL_API_KEY non configurée")
        
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }
        
        payload = {
            "model": model,
            "messages": messages,
            "stream": stream,
        }
        
        if stream:
            async with self.client.stream(
                "POST",
                f"{self.base_url}/chat/completions",
                headers=headers,
                json=payload,
            ) as response:
                response.raise_for_status()
                
                async for line in response.aiter_lines():
                    if line.startswith("data: "):
                        data = line[6:]
                        if data == "[DONE]":
                            break
                        try:
                            import json
                            chunk = json.loads(data)
                            content = chunk["choices"][0]["delta"].get("content", "")
                            if content:
                                yield content
                        except Exception:
                            continue
        else:
            response = await self.client.post(
                f"{self.base_url}/chat/completions",
                headers=headers,
                json=payload,
            )
            response.raise_for_status()
            data = response.json()
            yield data["choices"][0]["message"]["content"]
    
    async def count_tokens(self, text: str) -> int:
        """Estimation tokens (approximation)"""
        # ~4 caractères par token en moyenne
        return len(text) // 4


class GoogleProvider(BaseProvider):
    """Provider Google Gemini"""
    
    def __init__(self):
        self.api_key = settings.google_api_key
        self.base_url = "https://generativelanguage.googleapis.com/v1beta"
        self.client = httpx.AsyncClient(timeout=60.0)
        
    async def generate(
        self,
        messages: list[dict],
        model: str = "gemini-2.0-flash",
        stream: bool = True,
    ) -> AsyncGenerator[str, None]:
        """Génère une réponse avec Gemini"""
        if not self.api_key:
            raise ValueError("GOOGLE_API_KEY non configurée")
        
        # Convertit le format messages vers Gemini
        contents = []
        for msg in messages:
            role = "user" if msg["role"] == "user" else "model"
            if msg["role"] == "system":
                # Gemini n'a pas de role system, on l'ajoute comme user
                contents.insert(0, {
                    "role": "user",
                    "parts": [{"text": msg["content"]}]
                })
            else:
                contents.append({
                    "role": role,
                    "parts": [{"text": msg["content"]}]
                })
        
        payload = {
            "contents": contents,
            "generationConfig": {
                "temperature": 0.7,
            }
        }
        
        url = f"{self.base_url}/models/{model}:generateContent?key={self.api_key}"
        
        response = await self.client.post(url, json=payload)
        response.raise_for_status()
        data = response.json()
        
        content = data["candidates"][0]["content"]["parts"][0]["text"]
        yield content
    
    async def count_tokens(self, text: str) -> int:
        return len(text) // 4


class AnthropicProvider(BaseProvider):
    """Provider Anthropic Claude"""
    
    def __init__(self):
        self.api_key = settings.anthropic_api_key
        self.base_url = "https://api.anthropic.com/v1"
        self.client = httpx.AsyncClient(timeout=60.0)
        
    async def generate(
        self,
        messages: list[dict],
        model: str = "claude-3-5-haiku-latest",
        stream: bool = True,
    ) -> AsyncGenerator[str, None]:
        """Génère une réponse avec Claude"""
        if not self.api_key:
            raise ValueError("ANTHROPIC_API_KEY non configurée")
        
        headers = {
            "x-api-key": self.api_key,
            "anthropic-version": "2023-06-01",
            "Content-Type": "application/json",
        }
        
        # Extrait le system prompt
        system = ""
        chat_messages = []
        for msg in messages:
            if msg["role"] == "system":
                system += msg["content"] + "\n"
            else:
                chat_messages.append(msg)
        
        payload = {
            "model": model,
            "max_tokens": 4096,
            "system": system.strip(),
            "messages": chat_messages,
        }
        
        response = await self.client.post(
            f"{self.base_url}/messages",
            headers=headers,
            json=payload,
        )
        response.raise_for_status()
        data = response.json()
        
        yield data["content"][0]["text"]
    
    async def count_tokens(self, text: str) -> int:
        return len(text) // 4


class OpenAIProvider(BaseProvider):
    """Provider OpenAI GPT"""
    
    def __init__(self):
        self.api_key = settings.openai_api_key
        self.base_url = "https://api.openai.com/v1"
        self.client = httpx.AsyncClient(timeout=60.0)
        
    async def generate(
        self,
        messages: list[dict],
        model: str = "gpt-4o-mini",
        stream: bool = True,
    ) -> AsyncGenerator[str, None]:
        """Génère une réponse avec GPT"""
        if not self.api_key:
            raise ValueError("OPENAI_API_KEY non configurée")
        
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }
        
        payload = {
            "model": model,
            "messages": messages,
            "stream": stream,
        }
        
        if stream:
            async with self.client.stream(
                "POST",
                f"{self.base_url}/chat/completions",
                headers=headers,
                json=payload,
            ) as response:
                response.raise_for_status()
                
                async for line in response.aiter_lines():
                    if line.startswith("data: "):
                        data = line[6:]
                        if data == "[DONE]":
                            break
                        try:
                            import json
                            chunk = json.loads(data)
                            content = chunk["choices"][0]["delta"].get("content", "")
                            if content:
                                yield content
                        except Exception:
                            continue
        else:
            response = await self.client.post(
                f"{self.base_url}/chat/completions",
                headers=headers,
                json=payload,
            )
            response.raise_for_status()
            data = response.json()
            yield data["choices"][0]["message"]["content"]
    
    async def count_tokens(self, text: str) -> int:
        return len(text) // 4


class OpenRouterProvider(BaseProvider):
    """Provider OpenRouter (Qwen, backup, etc.)"""
    
    def __init__(self):
        self.api_key = settings.openrouter_api_key
        self.base_url = "https://openrouter.ai/api/v1"
        self.client = httpx.AsyncClient(timeout=60.0)
        
    async def generate(
        self,
        messages: list[dict],
        model: str,
        stream: bool = True,
    ) -> AsyncGenerator[str, None]:
        """Génère une réponse avec OpenRouter"""
        if not self.api_key:
            raise ValueError("OPENROUTER_API_KEY non configurée")
        
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "HTTP-Referer": "https://ethicasociety.fr", # Recommandé par OpenRouter
            "X-Title": "EthicaBot",
            "Content-Type": "application/json",
        }
        
        payload = {
            "model": model,
            "messages": messages,
            "stream": stream,
        }
        
        if stream:
            async with self.client.stream(
                "POST",
                f"{self.base_url}/chat/completions",
                headers=headers,
                json=payload,
            ) as response:
                response.raise_for_status()
                
                async for line in response.aiter_lines():
                    if line.startswith("data: "):
                        data = line[6:]
                        if data == "[DONE]":
                            break
                        try:
                            import json
                            chunk = json.loads(data)
                            content = chunk["choices"][0]["delta"].get("content", "")
                            if content:
                                yield content
                        except Exception:
                            continue
        else:
            response = await self.client.post(
                f"{self.base_url}/chat/completions",
                headers=headers,
                json=payload,
            )
            response.raise_for_status()
            data = response.json()
            yield data["choices"][0]["message"]["content"]
    
    async def count_tokens(self, text: str) -> int:
        return len(text) // 4


# ═══════════════════════════════════════════════════════════════
# FACTORY
# ═══════════════════════════════════════════════════════════════

# Cache pour réutiliser les instances de providers et leurs pools de connexion httpx
_provider_instances: dict[str, BaseProvider] = {}


def get_provider(model: str) -> BaseProvider:
    """
    Retourne le provider approprié pour un modèle.
    Utilise un cache pour réutiliser les instances et optimiser les performances.
    """
    from app.config import MODEL_PRICING
    
    if model not in MODEL_PRICING:
        # Fallback sur Mistral
        if "mistral" not in _provider_instances:
            _provider_instances["mistral"] = MistralProvider()
        return _provider_instances["mistral"]
    
    provider_name = MODEL_PRICING[model]["provider"]
    
    if provider_name not in _provider_instances:
        providers = {
            "mistral": MistralProvider,
            "google": GoogleProvider,
            "anthropic": AnthropicProvider,
            "openai": OpenAIProvider,
            "openrouter": OpenRouterProvider,
        }
        provider_class = providers.get(provider_name, MistralProvider)
        _provider_instances[provider_name] = provider_class()
    
    return _provider_instances[provider_name]
