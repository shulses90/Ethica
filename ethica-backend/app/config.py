"""
Ethica Bot - Configuration Module
🌿 Configuration centralisée avec validation Pydantic
"""

from functools import lru_cache
from typing import Literal
from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    """Configuration principale Ethica Bot"""
    
    # ═══════════════════════════════════════════════════════════════
    # APPLICATION
    # ═══════════════════════════════════════════════════════════════
    app_name: str = "EthicaBot"
    app_env: Literal["development", "staging", "production"] = "development"
    debug: bool = True
    secret_key: str = Field(..., min_length=32)
    
    # ═══════════════════════════════════════════════════════════════
    # DATABASE
    # ═══════════════════════════════════════════════════════════════
    database_url: str = "sqlite+aiosqlite:///./ethica.db"
    redis_url: str = "redis://localhost:6379/0"
    
    # ═══════════════════════════════════════════════════════════════
    # AI PROVIDERS
    # ═══════════════════════════════════════════════════════════════
    
    # 🇫🇷 Mistral AI (PRIORITAIRE)
    mistral_api_key: str | None = None
    
    # Google Gemini
    google_api_key: str | None = None
    
    # Anthropic Claude
    anthropic_api_key: str | None = None
    
    # OpenAI GPT
    openai_api_key: str | None = None
    
    # OpenRouter (Qwen, backup)
    openrouter_api_key: str | None = None
    
    # Recherche Web
    brave_search_api_key: str | None = None
    
    # ═══════════════════════════════════════════════════════════════
    # CHANNELS
    # ═══════════════════════════════════════════════════════════════
    telegram_bot_token: str | None = None
    discord_bot_token: str | None = None
    discord_client_id: str | None = None
    
    # ═══════════════════════════════════════════════════════════════
    # ECO ROUTING
    # ═══════════════════════════════════════════════════════════════
    eco_mode: Literal["eco", "balanced", "performance"] = "balanced"
    user_token_budget: float = 10.00  # euros par utilisateur par mois
    
    # Quotas par modèle (tokens max par session)
    quota_mistral_small: int = 5_000_000
    quota_mistral_large: int = 500_000
    quota_gpt4o_mini: int = 3_000_000
    quota_gpt4o: int = 100_000
    quota_claude_sonnet: int = 100_000
    
    # ═══════════════════════════════════════════════════════════════
    # SECURITY
    # ═══════════════════════════════════════════════════════════════
    encryption_key: str | None = None
    jwt_expiry_hours: int = 24
    
    # ═══════════════════════════════════════════════════════════════
    # GATEWAY
    # ═══════════════════════════════════════════════════════════════
    gateway_host: str = "0.0.0.0"
    gateway_port: int = 8765
    gateway_ws_path: str = "/ws"
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False


# ═══════════════════════════════════════════════════════════════
# MODÈLES ET PRICING (Janvier 2026)
# ═══════════════════════════════════════════════════════════════

MODEL_PRICING = {
    # 🇫🇷 Mistral (PRIORITAIRE)
    "mistral-small-latest": {"input": 0.10, "output": 0.30, "provider": "mistral", "eco": {"water": "💧", "co2": "🍃"}},
    "mistral-medium-latest": {"input": 0.40, "output": 2.00, "provider": "mistral", "eco": {"water": "💧💧", "co2": "☁️"}},
    "mistral-large-latest": {"input": 2.00, "output": 6.00, "provider": "mistral", "eco": {"water": "💧💧💧", "co2": "🏭"}},
    
    # OpenAI
    "gpt-4o-mini": {"input": 0.15, "output": 0.60, "provider": "openai", "eco": {"water": "💧", "co2": "🍃"}},
    "gpt-4o": {"input": 5.00, "output": 15.00, "provider": "openai", "eco": {"water": "💧💧💧", "co2": "🏭"}},
    
    # Anthropic
    "claude-3-5-haiku-latest": {"input": 0.25, "output": 1.25, "provider": "anthropic", "eco": {"water": "💧", "co2": "🍃"}},
    "claude-3-5-sonnet-latest": {"input": 3.00, "output": 15.00, "provider": "anthropic", "eco": {"water": "💧💧💧", "co2": "🏭"}},
    
    # Google
    "gemini-2.0-flash": {"input": 0.075, "output": 0.30, "provider": "google", "eco": {"water": "💧", "co2": "🍃"}},
    "gemini-2.0-pro": {"input": 1.25, "output": 5.00, "provider": "google", "eco": {"water": "💧💧", "co2": "☁️"}},
    
    # Qwen via OpenRouter
    "qwen/qwen-2.5-72b-instruct": {"input": 0.90, "output": 0.90, "provider": "openrouter", "eco": {"water": "💧💧", "co2": "☁️"}},
    
    # 🇫🇷 Mistral via OpenRouter
    "mistralai/mistral-small-24b-instruct-2501": {"input": 0.07, "output": 0.14, "provider": "openrouter", "eco": {"water": "💧", "co2": "🍃"}},
    "mistralai/mistral-medium": {"input": 2.75, "output": 8.10, "provider": "openrouter", "eco": {"water": "💧💧", "co2": "☁️"}},
    
    # Modèles Gratuits (OpenRouter Free Tier)
    "google/gemini-2.0-flash-exp:free": {"input": 0, "output": 0, "provider": "openrouter", "eco": {"water": "✨", "co2": "✨"}},
    "huggingfaceh4/zephyr-7b-beta:free": {"input": 0, "output": 0, "provider": "openrouter", "eco": {"water": "✨", "co2": "✨"}},
}

# Ordre de priorité pour le routing éco
ECO_MODEL_PRIORITY = [
    "google/gemini-2.0-flash-exp:free", # Gratuit !
    "huggingfaceh4/zephyr-7b-beta:free", # Gratuit !
    "gemini-2.0-flash",      # Très peu cher
    "mistralai/mistral-small-24b-instruct-2501", # 🇫🇷 Efficace & pas cher
    "mistral-small-latest",  # 🇫🇷 Souverain
    "gpt-4o-mini",           # Bon rapport qualité/prix
    "mistralai/mistral-medium", # 🇫🇷 Intermédiaire
    "mistral-medium-latest",
    "claude-3-5-haiku-latest",
    "mistral-large-latest",  # 🇫🇷 Premium
    "gemini-2.0-pro",
    "gpt-4o",               # Cher
    "claude-3-5-sonnet-latest",  # Le plus cher
]


@lru_cache()
def get_settings() -> Settings:
    """Singleton pour la configuration"""
    return Settings()
