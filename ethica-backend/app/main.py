"""
🌿 Ethica Bot - Gateway FastAPI
Point d'entrée principal de l'application
"""

from contextlib import asynccontextmanager
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import structlog

from app.config import get_settings
from app.gateway.websocket_handler import connection_manager
from app.gateway.session_manager import SessionManager
from app.brain.router import EcoRouter

# Configuration du logging structuré
structlog.configure(
    processors=[
        structlog.stdlib.filter_by_level,
        structlog.stdlib.add_logger_name,
        structlog.stdlib.add_log_level,
        structlog.processors.TimeStamper(fmt="iso"),
        structlog.processors.JSONRenderer()
    ],
    wrapper_class=structlog.stdlib.BoundLogger,
    context_class=dict,
    logger_factory=structlog.stdlib.LoggerFactory(),
)

logger = structlog.get_logger()
settings = get_settings()

# Gestionnaires globaux
session_manager = SessionManager()
eco_router = EcoRouter()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Cycle de vie de l'application"""
    logger.info("🌿 Ethica Bot - Démarrage...", env=settings.app_env)
    logger.info("🔌 Providers configurés", 
                mistral=bool(settings.mistral_api_key),
                google=bool(settings.google_api_key),
                anthropic=bool(settings.anthropic_api_key),
                openai=bool(settings.openai_api_key))
    yield
    logger.info("🌙 Ethica Bot - Arrêt gracieux...")


app = FastAPI(
    title="🌿 Ethica Bot",
    description="Intelligence Écoféministe Consciente - Veiller la Terre et éveiller les consciences",
    version="1.0.0",
    lifespan=lifespan,
)


# ═══════════════════════════════════════════════════════════════
# CORS (Frontend React)
# ═══════════════════════════════════════════════════════════════
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"] if settings.debug else ["https://ethicasociety.fr"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ═══════════════════════════════════════════════════════════════
# ROUTES API
# ═══════════════════════════════════════════════════════════════

@app.get("/")
async def root():
    """Page d'accueil"""
    return {
        "name": "🌿 Ethica Bot",
        "mission": "Veiller la Terre et éveiller les consciences",
        "status": "running",
        "eco_mode": settings.eco_mode,
    }


@app.get("/health")
async def health():
    """Healthcheck pour monitoring"""
    return {"status": "healthy", "eco_mode": settings.eco_mode}


@app.get("/api/models")
async def list_models():
    """Liste des modèles disponibles avec pricing"""
    from app.config import MODEL_PRICING
    return {
        "models": MODEL_PRICING,
        "eco_priority": eco_router.get_priority_list(),
    }


@app.get("/api/user/{user_id}/usage")
async def get_user_usage(user_id: str):
    """Statistiques d'utilisation utilisateur"""
    usage = await session_manager.get_user_usage(user_id)
    return usage


# ═══════════════════════════════════════════════════════════════
# WEBSOCKET GATEWAY
# ═══════════════════════════════════════════════════════════════

@app.websocket("/ws/{user_id}")
async def websocket_endpoint(websocket: WebSocket, user_id: str):
    """Point d'entrée WebSocket pour le chat en temps réel"""
    await connection_manager.connect(websocket, user_id)
    logger.info("🔗 Client connecté", user_id=user_id)
    
    try:
        while True:
            data = await websocket.receive_json()
            
            # Traitement du message
            response = await process_message(user_id, data)
            
            # Envoi de la réponse
            await connection_manager.send_personal(response, user_id)
            
    except WebSocketDisconnect:
        connection_manager.disconnect(user_id)
        logger.info("👋 Client déconnecté", user_id=user_id)


async def process_message(user_id: str, data: dict) -> dict:
    """Traite un message entrant et génère une réponse réelle via AI Provider + Outils"""
    message_text = data.get("message", "")
    seed_mode = data.get("seed_mode")
    preferred_model = data.get("model")
    
    # 1. Ajoute le message utilisateur à la session
    await session_manager.add_user_message(user_id, message_text)
    
    # 2. Sélection du modèle via routing éco-intelligent
    model = eco_router.select_model(
        query=message_text,
        preferred=preferred_model,
        user_id=user_id,
    )
    
    # 3. Préparation du contexte et du prompt
    from app.brain.tools import context_tool, search_tool, image_tool
    
    # Contexte temporel/spatial
    context_str = context_tool.get_context()
    
    messages = [{"role": "user", "content": message_text}]
    
    # Système Prompt
    system_content = f"Tu es Ethica, une IA écoféministe consciente.\n{context_str}\n"
    
    if seed_mode:
        from app.brain.persona import get_seed_prompt
        system_content += "\n" + get_seed_prompt(seed_mode)
    else:
        # Instructions par défaut pour les outils
        system_content += """
Si tu as besoin d'informations récentes sur l'actualité, la météo ou des faits précis, utilise la balise [SEARCH: ta requête].
Si l'utilisateur demande une image, utilise la balise [IMAGE: ta description].
Réponds toujours avec bienveillance et conscience écologique.
"""

    messages.insert(0, {"role": "system", "content": system_content})
    
    # 4. Boucle de génération (Agent Loop)
    from app.brain.providers import get_provider
    provider = get_provider(model)
    
    final_response = ""
    tool_used = False
    
    # Première passe
    full_output = ""
    try:
        # On ne stream pas la première passe pour analyser les outils plus facilement (simplification v1)
        async for chunk in provider.generate(messages, model=model, stream=False):
            full_output += chunk
    except Exception as e:
        logger.error("Erreur génération AI (Pass 1)", error=str(e), model=model)
        full_output = "Désolée, je rencontre une difficulté technique."

    # Détection d'outils (Naïf)
    if "[SEARCH:" in full_output:
        import re
        match = re.search(r"\[SEARCH: (.*?)\]", full_output)
        if match:
            query = match.group(1)
            search_result = await search_tool.search(query)
            
            # On ajoute le résultat au contexte et on relance
            messages.append({"role": "assistant", "content": full_output})
            messages.append({"role": "system", "content": f"RÉSULTAT RECHERCHE: {search_result}\nUtilise ces informations pour répondre à l'utilisateur."})
            
            tool_used = True
            try:
                # Seconde passe streaming
                async for chunk in provider.generate(messages, model=model, stream=False):
                    final_response += chunk
            except Exception as e:
                logger.error("Erreur génération AI (Pass 2)", error=str(e))
                final_response = "Erreur après recherche."
    
    elif "[IMAGE:" in full_output:
        # TODO: Implémenter génération image
        final_response = full_output + "\n(Génération d'image simulée...)"
    else:
        final_response = full_output

    # Si pas d'outil utilisé, la réponse finale est la première sortie
    if not tool_used and not final_response:
        final_response = full_output

    # Estimation des tokens
    # Note: On compte large si outils utilisés
    input_tokens = await provider.count_tokens(message_text) * (2 if tool_used else 1)
    output_tokens = await provider.count_tokens(final_response)
    total_tokens = input_tokens + output_tokens
    
    # 5. Ajoute la réponse assistant à la session
    session = await session_manager.add_assistant_message(
        user_id=user_id,
        content=final_response,
        model=model,
        tokens=total_tokens
    )
    
    # 6. Récupère l'impact cumulé
    usage = await session_manager.get_user_usage(user_id)
    
    return {
        "type": "message",
        "content": final_response,
        "model": model,
        "tokens_used": total_tokens,
        "session_id": session.id,
        "impact": usage["impact"]
    }


# ═══════════════════════════════════════════════════════════════
# DÉMARRAGE
# ═══════════════════════════════════════════════════════════════

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host=settings.gateway_host,
        port=settings.gateway_port,
        reload=settings.debug,
    )
