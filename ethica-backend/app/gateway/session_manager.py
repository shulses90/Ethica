"""
🌿 Ethica Bot - Session Manager
Gestion des sessions utilisateur avec mémoire contextuelle
"""

from datetime import datetime
from typing import Dict, List, Optional
from dataclasses import dataclass, field
from uuid import uuid4
import structlog

from app.config import get_settings

logger = structlog.get_logger()
settings = get_settings()


@dataclass
class Message:
    """Un message dans la conversation"""
    role: str  # user, assistant, system
    content: str
    timestamp: datetime = field(default_factory=datetime.utcnow)
    model: Optional[str] = None
    tokens: int = 0


@dataclass 
class Session:
    """Session de conversation utilisateur"""
    id: str
    user_id: str
    messages: List[Message] = field(default_factory=list)
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)
    
    # Métriques
    total_tokens: int = 0
    total_cost: float = 0.0
    
    # État
    active_seed_mode: Optional[str] = None  # sobriete_tech, detection_toxique, etc.
    
    # Impact Environnemental (cumulé)
    total_carbon_g: float = 0.0
    total_water_ml: float = 0.0
    
    def add_message(self, role: str, content: str, model: str = None, tokens: int = 0):
        """Ajoute un message à la session et calcule l'impact"""
        self.messages.append(Message(
            role=role,
            content=content,
            model=model,
            tokens=tokens,
        ))
        
        # Calcul de l'impact si tokens présents
        if tokens > 0 and model:
            from app.services.impact_service import ImpactService
            impact = ImpactService.calculate_impact(model, tokens)
            self.total_carbon_g += impact.carbon_g
            self.total_water_ml += impact.water_ml
            
        self.total_tokens += tokens
        self.updated_at = datetime.utcnow()
    
    def get_context_messages(self, max_messages: int = 20) -> List[dict]:
        """Retourne les derniers messages pour le contexte LLM"""
        recent = self.messages[-max_messages:] if len(self.messages) > max_messages else self.messages
        return [{"role": m.role, "content": m.content} for m in recent]
    
    def needs_compression(self, max_tokens: int = 8000) -> bool:
        """Vérifie si la session a besoin de compression"""
        return self.total_tokens > max_tokens


class SessionManager:
    """
    Gestionnaire des sessions utilisateur.
    Gère la mémoire conversationnelle avec compression intelligente.
    """
    
    def __init__(self):
        # Cache en mémoire (remplacer par Redis en prod)
        self.sessions: Dict[str, Session] = {}
        self.max_sessions_cached = 100
        
    async def get_or_create(self, user_id: str) -> Session:
        """Récupère ou crée une session pour l'utilisateur"""
        if user_id in self.sessions:
            return self.sessions[user_id]
        
        # Nouvelle session
        session = Session(
            id=str(uuid4()),
            user_id=user_id,
        )
        
        # Ajoute le system prompt Ethica
        from app.brain.persona import ETHICA_SYSTEM_PROMPT
        session.add_message("system", ETHICA_SYSTEM_PROMPT)
        
        self.sessions[user_id] = session
        logger.info("Nouvelle session créée", user_id=user_id, session_id=session.id)
        
        # Nettoie le cache si trop de sessions
        await self._cleanup_old_sessions()
        
        return session
    
    async def add_user_message(self, user_id: str, content: str) -> Session:
        """Ajoute un message utilisateur"""
        session = await self.get_or_create(user_id)
        session.add_message("user", content)
        return session
    
    async def add_assistant_message(
        self, 
        user_id: str, 
        content: str, 
        model: str,
        tokens: int
    ) -> Session:
        """Ajoute une réponse assistant"""
        session = await self.get_or_create(user_id)
        session.add_message("assistant", content, model=model, tokens=tokens)
        
        # Vérifie si compression nécessaire
        if session.needs_compression():
            await self._compress_session(session)
        
        return session
    
    async def set_seed_mode(self, user_id: str, mode: Optional[str]) -> Session:
        """Active un mode seed pour la session"""
        session = await self.get_or_create(user_id)
        session.active_seed_mode = mode
        
        if mode:
            from app.brain.persona import ETHICA_SEED_PROMPTS
            if mode in ETHICA_SEED_PROMPTS:
                session.add_message("system", ETHICA_SEED_PROMPTS[mode])
                logger.info("Mode seed activé", user_id=user_id, mode=mode)
        
        return session
    
    async def get_user_usage(self, user_id: str) -> dict:
        """Récupère les statistiques d'usage utilisateur"""
        session = self.sessions.get(user_id)
        
        if not session:
            return {
                "user_id": user_id,
                "total_tokens": 0,
                "total_cost": 0.0,
                "message_count": 0,
                "session_active": False,
            }
        
        return {
            "user_id": user_id,
            "session_id": session.id,
            "total_tokens": session.total_tokens,
            "total_cost": session.total_cost,
            "message_count": len(session.messages),
            "session_active": True,
            "created_at": session.created_at.isoformat(),
            "updated_at": session.updated_at.isoformat(),
            "active_seed_mode": session.active_seed_mode,
            "impact": {
                "carbon_g": round(session.total_carbon_g, 4),
                "water_ml": round(session.total_water_ml, 4)
            }
        }
    
    async def clear_session(self, user_id: str):
        """Efface la session utilisateur"""
        if user_id in self.sessions:
            del self.sessions[user_id]
            logger.info("Session effacée", user_id=user_id)
    
    async def _compress_session(self, session: Session):
        """Compresse les anciens messages en résumé"""
        if len(session.messages) <= 5:
            return
            
        # Garde le system prompt + les 4 derniers messages
        system_msg = session.messages[0]
        recent = session.messages[-4:]
        old_messages = session.messages[1:-4]
        
        if not old_messages:
            return
        
        # Crée un résumé (à améliorer avec LLM)
        summary_content = "📜 Résumé de la conversation précédente:\n"
        for msg in old_messages[-5:]:  # Résume les 5 derniers anciens messages
            summary_content += f"- [{msg.role}]: {msg.content[:100]}...\n"
        
        summary_msg = Message(
            role="system",
            content=summary_content,
        )
        
        # Reconstruit la session
        session.messages = [system_msg, summary_msg] + recent
        logger.info("Session compressée", 
                   user_id=session.user_id, 
                   messages_count=len(session.messages))
    
    async def _cleanup_old_sessions(self):
        """Nettoie les sessions les plus anciennes si cache plein"""
        if len(self.sessions) <= self.max_sessions_cached:
            return
        
        # Trie par date de mise à jour
        sorted_sessions = sorted(
            self.sessions.items(),
            key=lambda x: x[1].updated_at
        )
        
        # Supprime les plus anciennes
        to_remove = len(self.sessions) - self.max_sessions_cached
        for user_id, _ in sorted_sessions[:to_remove]:
            del self.sessions[user_id]
        
        logger.info("Cache sessions nettoyé", removed=to_remove)
