"""
🌿 Ethica Bot - WebSocket Connection Manager
Gestion des connexions WebSocket pour le chat temps réel
"""

from typing import Dict
from fastapi import WebSocket
import structlog

logger = structlog.get_logger()


class ConnectionManager:
    """
    Gestionnaire des connexions WebSocket.
    Permet le chat temps réel avec les utilisateurs.
    """
    
    def __init__(self):
        # Connexions actives par user_id
        self.active_connections: Dict[str, WebSocket] = {}
        
    async def connect(self, websocket: WebSocket, user_id: str):
        """Accepte et enregistre une nouvelle connexion"""
        await websocket.accept()
        
        # Déconnecte l'ancienne connexion si existante
        if user_id in self.active_connections:
            try:
                await self.active_connections[user_id].close()
            except Exception:
                pass
                
        self.active_connections[user_id] = websocket
        logger.info("Connexion WebSocket établie", user_id=user_id, 
                   total_connections=len(self.active_connections))
        
    def disconnect(self, user_id: str):
        """Supprime une connexion"""
        if user_id in self.active_connections:
            del self.active_connections[user_id]
            logger.info("Connexion WebSocket fermée", user_id=user_id,
                       total_connections=len(self.active_connections))
    
    async def send_personal(self, message: dict, user_id: str):
        """Envoie un message à un utilisateur spécifique"""
        if user_id in self.active_connections:
            try:
                await self.active_connections[user_id].send_json(message)
            except Exception as e:
                logger.error("Erreur envoi message", user_id=user_id, error=str(e))
                self.disconnect(user_id)
    
    async def broadcast(self, message: dict):
        """Envoie un message à tous les utilisateurs connectés"""
        disconnected = []
        
        for user_id, connection in self.active_connections.items():
            try:
                await connection.send_json(message)
            except Exception:
                disconnected.append(user_id)
        
        # Nettoie les connexions mortes
        for user_id in disconnected:
            self.disconnect(user_id)
    
    def get_connection_count(self) -> int:
        """Retourne le nombre de connexions actives"""
        return len(self.active_connections)
    
    def is_connected(self, user_id: str) -> bool:
        """Vérifie si un utilisateur est connecté"""
        return user_id in self.active_connections


# Singleton global
connection_manager = ConnectionManager()
